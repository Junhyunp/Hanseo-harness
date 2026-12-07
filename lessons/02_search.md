## 02. 검색어를 PDF 링크 목록으로 변환

**3~7분**　|　새 파일　`classroom/search.py`

검색어를 URL에 넣어 목록을 요청하고, 응답에서 논문마다 하나씩 있는 entry를 꺼냅니다.

keyword와 cfg를 받으면 id, title, url, pdf_url이 있는 사전 목록을 돌려줍니다. 다음 모듈은 이 중 pdf_url을 방문합니다.

### 파일 만들기

VS Code에서 `search.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/02_search.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
```

### 입력한 줄을 위에서부터 읽기

1. 각 단어 앞에 all:을 붙이고 AND로 연결합니다. 세 단어를 포함한 문서를 찾으려는 검색식입니다.
2. 검색식과 건수를 URL 쿼리 문자열로 인코딩합니다. 공백이나 콜론도 전송 가능한 형태로 바뀝니다.
3. 완성한 주소에 요청을 보내 검색 응답 바이트를 받습니다. 연습 모드에서는 자기 노트북의 HTTP 서버에 접속합니다.
4. 응답 XML을 파이썬에서 순회할 수 있는 트리로 읽습니다.
5. 루트 아래 entry 목록을 꺼냅니다. 이어지는 parse_entry가 각 항목의 PDF 링크를 골라 사전으로 정리합니다.

### 저장 후 실행

```bash
python check.py 2
```

**확인할 출력**　검색 | 2편. 마지막에 [2/8] search.py 확인 완료가 표시됩니다.

연습 검색어에서 발견한 두 편의 제목과 PDF 링크를 확인합니다. 이 시점의 결과는 내려받을 주소입니다.

**막히는 지점**　Atom 응답은 XML 네임스페이스를 씁니다. a:entry와 NS를 함께 써야 논문 항목을 찾을 수 있습니다.

### 02 전체 코드  ·  search.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""02. 검색어로 Atom 목록을 요청하고 PDF 링크를 찾는다."""
import re
from urllib.parse import urlencode, urlparse
from xml.etree import ElementTree as ET

from net_utils import get_feed, arxiv_https, search_scholar
from practice_server import ATOM, start_practice_server
from settings import uses_fixture

NS = {"a": ATOM}


def search_papers(keyword, cfg):
    terms = re.findall(r"[\w-]+", keyword)
    if not terms:
        raise ValueError("검색어를 한 단어 이상 입력하세요.")
    local = uses_fixture(cfg)
    if not local and cfg["live_source"] == "scholar":
        return search_scholar(keyword, cfg)
    endpoint = start_practice_server() + "/api/query" if local else "https://export.arxiv.org/api/query"
    # 수업 입력 시작
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
    # 수업 입력 끝
    if root.tag != f"{{{ATOM}}}feed":
        raise ValueError("검색 서버에서 논문 목록 형식의 응답을 받지 못했습니다.")
    papers = []
    for entry in entries:
        paper = parse_entry(entry, local)
        if paper is not None:
            papers.append(paper)
    return papers[:cfg["max_papers"]]


def parse_entry(entry, local):
    source = entry.findtext("a:id", "", NS).strip()
    if "/api/errors" in source:
        raise ValueError("검색 서버가 오류를 반환했습니다. 검색어를 확인하세요.")
    link = entry.find("a:link[@title='pdf']", NS)
    if not source or link is None or not link.get("href"):
        return None
    pdf_url = link.get("href")
    if not local:
        source, pdf_url = arxiv_https(source), arxiv_https(pdf_url)
    paper_id = urlparse(source).path.removeprefix("/abs/")
    title = " ".join(entry.findtext("a:title", "", NS).split())
    return {"id": paper_id, "title": title, "url": source, "pdf_url": pdf_url}
```

