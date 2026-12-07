"""04. PDF의 한 페이지를 (페이지 번호, 텍스트) 한 쌍으로 만든다."""
from pypdf import PdfReader


def read_pages(path):
    # 수업 입력 시작
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append((number, text))
    # 수업 입력 끝
    if not any(text for _, text in pages):
        raise ValueError("읽을 수 있는 본문이 없습니다. 이미지형 PDF는 OCR이 필요합니다.")
    return pages
