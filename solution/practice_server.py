"""Bundled, searchable Atom feed and PDF server for an offline classroom."""
import atexit
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlparse
from xml.etree import ElementTree as ET

FIXTURES = Path(__file__).resolve().parent / "fixtures"
ATOM = "http://www.w3.org/2005/Atom"
ET.register_namespace("", ATOM)
_SERVER = None


def catalog():
    return json.loads((FIXTURES / "catalog.json").read_text(encoding="utf-8"))


def _feed(rows, base):
    feed = ET.Element(f"{{{ATOM}}}feed")
    for row in rows:
        entry = ET.SubElement(feed, f"{{{ATOM}}}entry")
        ET.SubElement(entry, f"{{{ATOM}}}id").text = f"{base}/abs/{row['id']}"
        ET.SubElement(entry, f"{{{ATOM}}}title").text = row["title"]
        ET.SubElement(entry, f"{{{ATOM}}}link", title="pdf", rel="related",
                      href=f"{base}/pdf/{row['id']}", type="application/pdf")
    return ET.tostring(feed, encoding="utf-8", xml_declaration=True)


class PracticeHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        url = urlparse(self.path)
        base = f"http://127.0.0.1:{self.server.server_port}"
        records = catalog()
        if url.path == "/api/query":
            params = parse_qs(url.query)
            raw = params.get("search_query", [""])[0]
            words = raw.replace("all:", "").replace('"', "").casefold().split()
            try:
                count = max(0, int(params.get("max_results", ["2"])[0]))
            except ValueError:
                self.send_error(400)
                return
            rows = [r for r in records if all(w in r["keywords"] for w in words if w != "and")]
            data = _feed(rows[:count], base)
            mime = "application/atom+xml"
        else:
            row = next((r for r in records if url.path == "/pdf/" + r["id"]), None)
            if not row:
                self.send_error(404)
                return
            data = (FIXTURES / (row["id"] + ".pdf")).read_bytes()
            mime = "application/pdf"
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def _stop_server():
    """Stop the serve_forever loop before closing the socket at interpreter exit."""
    _SERVER.shutdown()
    _SERVER.server_close()


def start_practice_server():
    """Return one loopback origin for this process; no external connection."""
    global _SERVER
    if _SERVER is None:
        _SERVER = ThreadingHTTPServer(("127.0.0.1", 0), PracticeHandler)
        Thread(target=_SERVER.serve_forever, daemon=True).start()
        atexit.register(_stop_server)
    return f"http://127.0.0.1:{_SERVER.server_port}"
