## 03. 원문 링크를 따라 PDF 저장

**7~10분**　|　새 파일　`classroom/downloader.py`

검색 결과에서 얻은 URL에 두 번째 HTTP 요청을 보내고, PDF가 맞는지 확인한 뒤 디스크에 기록합니다.

paper와 cfg를 받아 저장된 파일의 Path를 돌려줍니다. 다음 모듈은 이 경로를 PdfReader에 전달합니다.

### 파일 만들기

VS Code에서 `downloader.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/03_downloader.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    url = paper["pdf_url"]
    data = fetch_bytes(url, local, limit=40 * 1024**2)
    if not is_pdf(data):
        raise ValueError("서버 응답에서 읽을 수 있는 PDF를 찾지 못했습니다.")
    save_bytes(target, data)
```

### 입력한 줄을 위에서부터 읽기

1. 논문 사전에서 PDF 파일을 직접 가리키는 주소를 읽습니다.
2. 주소에서 원문 바이트를 받습니다. 실습에서는 파일 하나의 크기를 40 MiB까지 허용합니다.
3. 응답을 PDF로 열어볼 수 있는지 검사합니다.
4. 서버가 오류 페이지 등을 보내면 이유를 남기고 현재 문서 처리를 멈춥니다.
5. 검사를 통과한 바이트를 target에 저장합니다. 함수 끝에서 돌려주는 target이 다음 단계의 입력입니다.

### 저장 후 실행

```bash
python check.py 3
```

**확인할 출력**　다운로드 | downloads/practice 안의 PDF 파일명과 크기. 마지막에 [3/8] downloader.py 확인 완료가 표시됩니다.

검색 목록의 첫 PDF가 downloads 아래 만들어지는지 보고, 파일을 열어 실제 페이지를 확인합니다.

**막히는 지점**　논문 소개 주소 url과 원문 파일 주소 pdf_url은 용도가 다릅니다. 소개 페이지의 HTML은 PDF 검사에서 걸러집니다.

### 03 전체 코드  ·  downloader.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""03. 검색한 논문의 pdf_url을 방문해 PDF 원문을 파일로 저장한다."""
import re
from io import BytesIO

from pypdf import PdfReader
from pypdf.errors import PyPdfError
from net_utils import fetch_bytes, save_bytes
from settings import ROOT, uses_fixture


def download_pdf(paper, cfg):
    local = uses_fixture(cfg)
    dataset = "practice" if local else cfg["live_source"]
    file_id = re.sub(r"[^a-zA-Z0-9._-]", "_", paper["id"])
    target = ROOT / "downloads" / dataset / (file_id + ".pdf")
    if target.is_file() and is_pdf(target.read_bytes()):
        return target
    # 수업 입력 시작
    url = paper["pdf_url"]
    data = fetch_bytes(url, local, limit=40 * 1024**2)
    if not is_pdf(data):
        raise ValueError("서버 응답에서 읽을 수 있는 PDF를 찾지 못했습니다.")
    save_bytes(target, data)
    # 수업 입력 끝
    return target


def is_pdf(data):
    if b"%PDF-" not in data[:1024]:
        return False
    try:
        return len(PdfReader(BytesIO(data)).pages) > 0
    except (PyPdfError, ValueError, KeyError, IndexError, TypeError):
        return False
```

