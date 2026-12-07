"""모델의 JSON 구조·근거를 확인하고 검증한 항목을 통합합니다."""
import logging
import re
import sys
import unicodedata

KINDS = ("목적", "방법", "결과")
# 일부 PDF 글꼴에서 pypdf가 내는 fontTools 안내 경고가 수업 화면을 덮지 않도록 한다.
logging.getLogger("pypdf").setLevel(logging.ERROR)


def _normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def _match_key(text):
    """대조용 키: 합자(ﬁ) 분해, 대소문자·공백·문장부호·줄바꿈 하이픈(fre- quent) 차이를 무시한다."""
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())


def validate_findings(data, pages):
    """페이지 번호와 연속 인용을 확인합니다. 근거가 맞지 않는 항목은 제외하고 기록합니다.
    요약의 의미 일치는 사람이 확인합니다."""
    if not isinstance(data, dict) or not isinstance(data.get("findings"), list):
        raise ValueError("응답 JSON에 findings 목록이 없습니다.")
    if len(data["findings"]) > 6:
        raise ValueError("응답이 허용한 항목 수 6개를 넘었습니다.")
    sources = {}
    for number, text in pages:
        sources.setdefault(number, []).append(_match_key(text))
    findings, rejected = [], []
    for item in data["findings"]:
        if not isinstance(item, dict) or item.get("kind") not in KINDS:
            rejected.append("유효한 kind 없음")
            continue
        page = item.get("page")
        if type(page) is not int or page not in sources:
            rejected.append(f"입력 범위 밖 페이지 {page!r}")
            continue
        if any(not isinstance(item.get(k), str) or not item[k].strip() for k in ("text", "quote")):
            rejected.append(f"p.{page} 요약 또는 인용 비어 있음")
            continue
        key = _match_key(item["quote"])
        if len(key) < 12:
            rejected.append(f"p.{page} 인용이 너무 짧음")
            continue
        if not any(key in source for source in sources[page]):
            rejected.append(f"p.{page} 인용 불일치")
            continue
        findings.append({"kind": item["kind"], "text": _normalize(item["text"]),
                         "page": page, "quote": _normalize(item["quote"])})
    if rejected:
        print(f"  근거 확인 실패로 제외 {len(rejected)}건 · {', '.join(rejected)}", file=sys.stderr)
        if not findings:
            raise ValueError(f"원문에서 확인된 근거가 없습니다 ({rejected[0]}). 원문 근거를 확인하세요.")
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
