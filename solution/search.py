"""02. 검색어로 Atom 목록을 요청하고 PDF 링크를 찾는다."""
import re
from urllib.parse import urlencode, urlparse
from xml.etree import ElementTree as ET

from net_utils import get_feed, arxiv_https, search_scholar
from practice_server import ATOM, start_practice_server
from settings import uses_fixture

NS = {"a": ATOM}


def search_papers(keyword, cfg):
    terms = re.findall(r"[\w-]+", keyword)
    if not terms:
        raise ValueError("검색어를 한 단어 이상 입력하세요.")
    local = uses_fixture(cfg)
    if not local and cfg["live_source"] == "scholar":
        return search_scholar(keyword, cfg)
    endpoint = start_practice_server() + "/api/query" if local else "https://export.arxiv.org/api/query"
    # 수업 입력 시작
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
    # 수업 입력 끝
    if root.tag != f"{{{ATOM}}}feed":
        raise ValueError("검색 서버에서 논문 목록 형식의 응답을 받지 못했습니다.")
    papers = []
    for entry in entries:
        paper = parse_entry(entry, local)
        if paper is not None:
            papers.append(paper)
    return papers[:cfg["max_papers"]]


def parse_entry(entry, local):
    source = entry.findtext("a:id", "", NS).strip()
    if "/api/errors" in source:
        raise ValueError("검색 서버가 오류를 반환했습니다. 검색어를 확인하세요.")
    link = entry.find("a:link[@title='pdf']", NS)
    if not source or link is None or not link.get("href"):
        return None
    pdf_url = link.get("href")
    if not local:
        source, pdf_url = arxiv_https(source), arxiv_https(pdf_url)
    paper_id = urlparse(source).path.removeprefix("/abs/")
    title = " ".join(entry.findtext("a:title", "", NS).split())
    return {"id": paper_id, "title": title, "url": source, "pdf_url": pdf_url}
