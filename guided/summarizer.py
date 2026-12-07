"""논문 한 편을 구간별로 요약하고, 전체 논문의 목적·방법·결과를 합칩니다."""
from evidence import combine_findings
from page_chunks import coverage, split_pages
from provider import generate


def summarize(pages, cfg):
    chunks = split_pages(pages, cfg["chunk_chars"])
    findings = []
    # 수업 입력 시작
    selected = chunks[:cfg["max_chunks"]]
    for chunk in selected:
        findings.extend(generate(chunk, cfg))
    accepted = combine_findings(findings)
    # 수업 입력 끝
    result = coverage(pages, chunks, selected)
    result["findings"] = accepted
    if not accepted:
        result["warnings"].append("처리한 본문에서 근거를 확인한 요약 항목이 없습니다.")
    return result
