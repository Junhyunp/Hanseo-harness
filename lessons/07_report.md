## 07. 근거 페이지가 열리는 보고서 만들기

**21~25분**　|　새 파일　`classroom/report.py`

결론 옆에 쪽 링크를 달고, 아래에는 원문 표현을 남겨 읽는 사람이 즉시 비교할 수 있게 합니다.

입력은 문서 정보와 요약의 쌍입니다. 반환값은 최신 output/report.md의 경로입니다. 같은 실행에서 모드·제공사별 사본도 저장합니다.

### 파일 만들기

VS Code에서 `report.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/07_report.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    page = item["page"]
    reference = f"[PDF p.{page}]({pdf_link}#page={page})"
    sentence = f"- **{item['kind']}** · {item['text']} ({reference})"
    evidence = f"  - 원문 근거 · “{item['quote']}”"
    return [sentence, evidence]
```

### 입력한 줄을 위에서부터 읽기

1. 검증된 항목 사전에서 근거의 PDF 쪽 번호를 꺼냅니다.
2. 읽는 사람에게 보일 쪽 이름과 PDF 뷰어에 전달할 #page 값을 하나의 Markdown 링크로 만듭니다.
3. 항목의 종류, 한국어 요약, 방금 만든 링크를 한 줄로 합칩니다.
4. 바로 아래에 들여쓴 원문 인용 줄을 추가합니다.
5. 두 문자열을 순서대로 반환하면 호출한 쪽에서 보고서 줄 목록에 이어 붙일 수 있습니다.

### 저장 후 실행

```bash
python check.py 7
```

**확인할 출력**　보고서 | output/report.md. 마지막에 [7/8] report.py 확인 완료가 표시됩니다.

생성된 Markdown을 미리 보기로 열어 쪽 번호와 원문 인용이 함께 적혔는지 확인합니다.

**막히는 지점**　보고서에서 PDF를 여는 상대경로는 output 폴더를 기준으로 계산합니다. 복사할 때 downloads 폴더도 함께 보관합니다.

### 07 전체 코드  ·  report.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""검증된 요약과 원문 근거를 Markdown 보고서로 저장한다."""

import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote


OUTPUT = Path(__file__).resolve().parent / "output"
SOURCE_NAMES = {"arxiv": "arXiv", "scholar": "Google Scholar (SerpApi)"}


def format_finding(item, pdf_link):
    """근거 한 건을 보고서의 두 줄로 만든다."""
    # 수업 입력 시작
    page = item["page"]
    reference = f"[PDF p.{page}]({pdf_link}#page={page})"
    sentence = f"- **{item['kind']}** · {item['text']} ({reference})"
    evidence = f"  - 원문 근거 · “{item['quote']}”"
    return [sentence, evidence]
    # 수업 입력 끝


def write_complete(path, text):
    with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary_path = Path(file.name)
    try:
        temporary_path.write_text(text, encoding="utf-8")
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


def save_report(keyword, results, cfg, failures=None):
    failures = failures or []
    practice = cfg["mode"] == "practice"
    fixture = practice or cfg["live_source"] == "fixture"
    tag = "practice" if practice else cfg["provider"]
    model = "교육용 응답 재현" if practice else f"{tag} / {cfg['models'][tag]}"
    source = "교육용 가상 논문" if fixture else SOURCE_NAMES[cfg["live_source"]]
    lines = [f"# {keyword} · 논문 요약", "", f"- 수집 출처 · {source}",
             f"- 요약 방식 · {model}", f"- 처리 완료 {len(results)}편 · 실패 {len(failures)}편", ""]
    if not results and not failures:
        lines += ["검색된 문서가 없습니다.", ""]

    for paper, summary in results:
        relative = Path(os.path.relpath(paper["local_pdf"], OUTPUT)).as_posix()
        pdf_link = quote(relative, safe="/.")
        lines += [f"## {paper['title']}", "", f"[내려받은 원문 PDF]({pdf_link})"]
        if not fixture:
            lines.append(f"[{source} 논문 페이지]({paper['url']})")
        lines += ["", f"전체 {summary['pages']}쪽 중 본문을 전달한 페이지 "
                      f"{len(summary['processed_pages'])}쪽 · 처리한 묶음 {summary['chunks']}개", ""]
        findings = summary["findings"]
        for item in findings:
            lines.extend(format_finding(item, pdf_link))
        missing = [kind for kind in ("목적", "방법", "결과") if all(f["kind"] != kind for f in findings)]
        if missing:
            lines.append(f"- 처리한 본문에서 근거 미확인 · {', '.join(missing)}")
        lines.extend(f"> {warning}" for warning in summary["warnings"])
        lines.append("")
    if failures:
        lines += ["## 처리 실패", ""]
        lines.extend(f"- {paper['title']} · {reason}" for paper, reason in failures)

    OUTPUT.mkdir(exist_ok=True)
    text = "\n".join(lines).rstrip() + "\n"
    write_complete(OUTPUT / f"report-{tag}.md", text)
    latest = OUTPUT / "report.md"
    write_complete(latest, text)
    return latest
```

