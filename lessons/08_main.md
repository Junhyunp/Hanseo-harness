## 08. 한 명령으로 검색부터 요약까지 실행

**25~30분**　|　새 파일　`classroom/main.py`

지금까지 만든 모듈을 문서 한 편에 차례로 적용한 뒤, 논문 전체의 결과를 보고서로 저장합니다.

검색어 하나를 받아 PDF 파일, 페이지별 본문, 검증한 요약, Markdown 보고서를 만듭니다. 두 번째 검색어로 바꾸면 같은 흐름을 재사용합니다.

### 파일 만들기

VS Code에서 `main.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/08_main.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    path = download_pdf(paper, cfg)
    pages = read_pages(path)
    summary = summarize(pages, cfg)
    paper["local_pdf"] = path
    return paper, summary
```

### 입력한 줄을 위에서부터 읽기

1. 검색으로 찾은 한 편의 원문을 다운로드하고 저장 위치를 받습니다.
2. 방금 저장한 PDF를 열어 페이지 목록으로 바꿉니다.
3. 같은 페이지 목록과 설정으로 논문 한 편의 요약을 얻습니다.
4. 논문 정보에 내려받은 파일의 경로를 기록해 보고서가 원문에 연결될 수 있게 합니다.
5. 논문 정보와 요약을 쌍으로 반환합니다. 바깥 반복문에서 결과를 모은 뒤 save_report가 한 번 저장합니다.

### 저장 후 실행

```bash
python check.py 8
```

**확인할 출력**　처리 완료 2편 · 실패 0편. 마지막에 [8/8] main.py 확인 완료가 표시됩니다.

드론 문서 두 편의 완료 건수와 보고서 경로를 확인합니다. 검색어를 바꿔 예지보전 문서 한 편에서도 동일하게 실행합니다.

**막히는 지점**　run에서는 한 편이 실패해도 나머지 문서를 계속 처리합니다. 성공 수치와 실패 목록을 함께 읽어야 누락된 문서를 알 수 있습니다.

### 08 전체 코드  ·  main.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""실행 예: python main.py "drone object tracking" """

import argparse
import sys
from time import perf_counter

from downloader import download_pdf
from reader import read_pages
from report import save_report
from search import search_papers
from settings import load_settings
from summarizer import summarize


def process_paper(paper, cfg):
    """한 편의 링크를 PDF 파일, 페이지 목록, 검증된 요약 순서로 변환한다."""
    # 수업 입력 시작
    path = download_pdf(paper, cfg)
    pages = read_pages(path)
    summary = summarize(pages, cfg)
    paper["local_pdf"] = path
    return paper, summary
    # 수업 입력 끝


def run(keyword):
    started = perf_counter()
    cfg = load_settings()
    papers = search_papers(keyword, cfg)
    print(f"검색 결과 {len(papers)}편 · {perf_counter() - started:.1f}초")

    results = []
    failures = []
    for index, paper in enumerate(papers, 1):
        print(f"[{index}/{len(papers)}] {paper['title']}", flush=True)
        paper_started = perf_counter()
        try:
            collected, summary = process_paper(paper, cfg)
        except (OSError, ValueError, RuntimeError) as error:
            failures.append((paper, str(error)))
            print(f"  처리 실패 · {error}", file=sys.stderr)
            continue
        results.append((collected, summary))
        print(f"  근거 {len(summary['findings'])}건 · {perf_counter() - paper_started:.1f}초")

    path = save_report(keyword, results, cfg, failures)
    print(f"처리 완료 {len(results)}편 · 실패 {len(failures)}편 · 총 {perf_counter() - started:.1f}초")
    print(f"보고서 {path}")
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keyword", help="띄어쓰기가 있는 검색어는 큰따옴표로 감싸세요.")
    try:
        sys.exit(run(parser.parse_args().keyword))
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"실행 중단 · {error}")
```

