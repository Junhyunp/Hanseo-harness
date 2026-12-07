"""모델의 JSON 구조·근거를 확인하고 검증한 항목을 통합합니다."""
import unicodedata

KINDS = ("목적", "방법", "결과")


def _normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def validate_findings(data, pages):
    """페이지 번호와 연속 인용을 확인합니다. 요약의 의미 일치는 사람이 확인합니다."""
    if not isinstance(data, dict) or not isinstance(data.get("findings"), list):
        raise ValueError("응답 JSON에 findings 목록이 없습니다.")
    if len(data["findings"]) > 6:
        raise ValueError("응답이 허용한 항목 수 6개를 넘었습니다.")
    sources = {}
    for number, text in pages:
        sources.setdefault(number, []).append(_normalize(text))
    findings = []
    for item in data["findings"]:
        if not isinstance(item, dict) or item.get("kind") not in KINDS:
            raise ValueError("요약 항목에 유효한 kind가 없습니다.")
        page = item.get("page")
        if type(page) is not int or page not in sources:
            raise ValueError(f"입력 범위에 없는 근거 페이지입니다 ({page!r}).")
        if any(not isinstance(item.get(k), str) or not item[k].strip() for k in ("text", "quote")):
            raise ValueError(f"p.{page}의 요약 또는 원문 인용이 비었습니다.")
        quotation = _normalize(item["quote"])
        if not any(quotation in source for source in sources[page]):
            raise ValueError(f"p.{page}에서 인용문을 찾을 수 없습니다. 원문 근거를 확인하세요.")
        findings.append({"kind": item["kind"], "text": _normalize(item["text"]),
                         "page": page, "quote": quotation})
    return findings


def combine_findings(findings):
    """항목별로 근거가 서로 다른 요약을 앞에서부터 최대 2건씩 보존합니다."""
    selected = []
    for kind in KINDS:
        seen = set()
        for item in findings:
            marker = _normalize(item["quote"]).casefold()
            if item["kind"] == kind and marker not in seen:
                selected.append(item)
                seen.add(marker)
                if len(seen) == 2:
                    break
    return selected
