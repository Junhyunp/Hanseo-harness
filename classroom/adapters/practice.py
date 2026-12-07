"""교육용 PDF에 대응하는 예시 응답을 읽습니다. 원격 모델을 호출하지 않습니다."""
from practice_server import catalog


def generate(pages, cfg):
    evidence = [(n, " ".join(text.split())) for n, text in pages]
    matches = []
    for paper in catalog():
        for finding in paper["findings"]:
            if any(n == finding["page"] and finding["quote"] in text for n, text in evidence):
                matches.append(finding)
    return {"findings": matches}
