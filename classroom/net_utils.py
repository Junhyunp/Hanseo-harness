"""공통 설치 코드. HTTP 요청, 재시도와 파일 교체를 담당한다."""
import hashlib
import json
import os
import re
import ssl
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from settings import ROOT

_last_public_request = 0.0
USER_AGENT = "Mozilla/5.0 (compatible; Hanseo-Research-Teaching-Lab/2.0)"
SERPAPI_ENDPOINT = "https://serpapi.com/search.json"
# 프로그램의 PDF 다운로드를 403/418로 막는 출판·공유 사이트. 검색 결과에서 미리 건너뛴다.
BLOCKED_PDF_HOSTS = ("researchgate.net", "sciencedirect.com", "mdpi.com", "ieeexplore.ieee.org")
SSL_HINT = ("SSL 인증서 확인 실패 (Windows는 PowerShell에서 'curl.exe -sI https://arxiv.org'를 "
            "한 번 실행한 뒤 다시 시도하세요)")


def arxiv_https(url):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or parsed.hostname not in (
        "arxiv.org", "www.arxiv.org", "export.arxiv.org"
    ):
        raise ValueError("arXiv PDF 링크의 주소를 확인하세요.")
    return parsed._replace(scheme="https").geturl()


def fetch_bytes(url, local, limit):
    global _last_public_request
    if not local and urlparse(url).scheme != "https":
        raise ValueError(f"외부 문서는 https:// 주소만 내려받습니다 · {url}")
    for attempt in range(3):
        if not local:
            time.sleep(max(0, _last_public_request + 3.1 - time.monotonic()))
            _last_public_request = time.monotonic()
        req = Request(url, headers={"User-Agent": USER_AGENT,
                                    "Accept": "application/pdf, application/xml;q=0.9, */*;q=0.5"})
        try:
            with urlopen(req, timeout=30) as response:
                if not local and urlparse(response.geturl()).scheme != "https":
                    raise ValueError(f"https가 아닌 주소로 이동해 내려받지 않았습니다 · {url}")
                data = response.read(limit + 1)
            if len(data) > limit:
                raise ValueError(f"파일이 다운로드 한도 {limit:,}바이트를 넘었습니다.")
            return data
        except HTTPError as exc:
            after = exc.headers.get("Retry-After", "")
            exc.close()
            if exc.code not in (408, 429, 500, 502, 503, 504) or attempt == 2:
                raise RuntimeError(f"HTTP {exc.code} · {url}") from exc
            if after and (not after.isdigit() or int(after) > 30):
                raise RuntimeError(f"서버 대기 요청 · Retry-After {after}") from exc
            time.sleep(max(2 ** attempt, int(after or 0)))
        except (URLError, TimeoutError, ConnectionError) as exc:
            if is_ssl_cert_error(exc):
                raise RuntimeError(f"{SSL_HINT} · {url}") from exc
            if attempt == 2:
                raise RuntimeError(f"문서 수집 연결 실패 · {url}") from exc
            time.sleep(2 ** attempt)


def is_ssl_cert_error(exc):
    """루트 인증서가 없어 서버 인증서를 확인하지 못한 경우인지 확인한다."""
    reason = getattr(exc, "reason", exc)
    return isinstance(reason, ssl.SSLCertVerificationError) or "CERTIFICATE_VERIFY_FAILED" in str(reason)


def is_blocked_host(url):
    host = (urlparse(url).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in BLOCKED_PDF_HOSTS)


def get_feed(url, local):
    if local:
        return fetch_bytes(url, True, limit=2 * 1024**2)
    key = hashlib.sha256(url.encode("utf-8")).hexdigest()
    path = ROOT / "downloads" / "search" / (key + ".xml")
    if path.exists() and time.time() - path.stat().st_mtime < 86400:
        return path.read_bytes()
    raw = fetch_bytes(url, False, limit=2 * 1024**2)
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError("검색 서버가 올바른 XML을 보내지 않았습니다.") from exc
    if root.tag == "{http://www.w3.org/2005/Atom}feed" and b"/api/errors" not in raw:
        save_bytes(path, raw)
    return raw


def save_bytes(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        name = tmp.name
    try:
        with open(name, "wb") as stream:
            stream.write(data)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def search_scholar(keyword, cfg):
    """SerpApi의 google_scholar 엔진으로 검색하고, PDF 링크가 있는 결과만 돌려준다."""
    api_key = os.getenv("SERPAPI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("SERPAPI_API_KEY 환경변수를 설정하세요. (https://serpapi.com 가입 후 API Key 복사)")
    # PDF가 없는 결과를 건너뛰어도 max_papers편을 채우도록 여유 있게 요청한다(SerpApi 최대 20).
    num = min(max(cfg["max_papers"] * 3, 10), 20)
    data = scholar_json({"engine": "google_scholar", "q": keyword, "num": num}, api_key)
    papers = []
    for item in data.get("organic_results") or []:
        paper = parse_scholar_result(item)
        if paper is not None and all(p["id"] != paper["id"] for p in papers):
            papers.append(paper)
        if len(papers) == cfg["max_papers"]:
            break
    if not papers:
        raise ValueError("검색 결과에서 바로 내려받을 수 있는 PDF를 찾지 못했습니다. 영어 키워드로 다시 시도해 보세요.")
    return papers


def parse_scholar_result(item):
    """organic_results 한 항목을 {id, title, url, pdf_url}로 바꾼다. PDF가 없으면 None."""
    if not isinstance(item, dict):
        return None
    title = " ".join(str(item.get("title") or "").split())
    pdf_url = ""
    for resource in item.get("resources") or []:
        link = str(resource.get("link") or "") if isinstance(resource, dict) else ""
        is_pdf = str(resource.get("file_format") or "").upper() == "PDF" if link else False
        if (link and (is_pdf or ".pdf" in link.lower()) and urlparse(link).scheme == "https"
                and not is_blocked_host(link)):
            pdf_url = link
            break
    if not title or not pdf_url:
        return None
    raw_id = str(item.get("result_id") or "") or hashlib.sha256(pdf_url.encode("utf-8")).hexdigest()[:16]
    paper_id = re.sub(r"[^A-Za-z0-9._-]+", "_", raw_id).strip("._")
    page = str(item.get("link") or "")
    if urlparse(page).scheme not in ("http", "https"):
        page = pdf_url
    return {"id": paper_id or hashlib.sha256(pdf_url.encode("utf-8")).hexdigest()[:16],
            "title": title, "url": page, "pdf_url": pdf_url}


def scholar_json(params, api_key):
    """SerpApi 응답 JSON. 같은 검색은 하루 동안 저장본을 써서 무료 검색 횟수를 아낀다."""
    key = hashlib.sha256(urlencode(sorted(params.items())).encode("utf-8")).hexdigest()
    path = ROOT / "downloads" / "search" / ("scholar-" + key + ".json")
    if path.exists() and time.time() - path.stat().st_mtime < 86400:
        return json.loads(path.read_text(encoding="utf-8"))
    url = SERPAPI_ENDPOINT + "?" + urlencode({**params, "api_key": api_key})
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with urlopen(req, timeout=60) as response:
            raw = response.read(5 * 1024**2)
    except HTTPError as exc:
        status = exc.code
        exc.close()
        if status in (401, 403):
            raise ValueError(f"SerpApi가 API 키를 거부했습니다 (HTTP {status}). "
                             "대시보드의 API Key를 다시 복사해 SERPAPI_API_KEY에 설정하세요.") from None
        if status == 429:
            raise ValueError("SerpApi 검색 한도를 넘었습니다 (HTTP 429). 잠시 후 다시 시도하거나 "
                             'config.toml에서 live_source = "arxiv" 또는 mode = "practice"로 바꿔 실행하세요.') from None
        raise RuntimeError(f"SerpApi HTTP {status}. 잠시 후 다시 실행하세요.") from None
    except (URLError, TimeoutError, ConnectionError) as exc:
        # 오류 메시지에 API 키가 든 주소를 남기지 않는다.
        if is_ssl_cert_error(exc):
            raise RuntimeError(f"SerpApi {SSL_HINT}") from None
        raise RuntimeError("SerpApi 연결 실패. 인터넷 연결과 프록시를 확인하세요.") from None
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeError, ValueError):
        raise ValueError("SerpApi가 올바른 JSON을 보내지 않았습니다.") from None
    if not isinstance(data, dict):
        raise ValueError("SerpApi가 올바른 JSON을 보내지 않았습니다.")  # noqa: TRY004 - main.py가 ValueError로 처리
    error = str(data.get("error") or "")
    if error and "hasn't returned any results" not in error:
        raise ValueError(f"SerpApi 오류 · {error}")
    if not error:
        save_bytes(path, raw)
    return data
