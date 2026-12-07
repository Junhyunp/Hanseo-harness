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
