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
