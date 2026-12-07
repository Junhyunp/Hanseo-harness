"""각 단계까지 만든 모듈만 불러오는 수업용 확인 도구. 예: python check.py 3"""
import argparse
from pathlib import Path

TOPIC = "drone object tracking"
ROOT = Path(__file__).resolve().parent
FILES = ("settings", "search", "downloader", "reader", "provider", "summarizer", "report", "main")


def check(stage):
    # 나중에 작성할 모듈을 아직 import하지 않는다.
    from settings import load_settings
    cfg = load_settings()
    print(f"설정 | mode={cfg['mode']} | provider={cfg['provider']} | max_papers={cfg['max_papers']}")
    if stage == 1:
        return
    if stage == 8:
        from main import run
        if run(TOPIC):
            raise ValueError("실패한 논문이 있습니다. 위 오류를 확인하세요.")
        return
    from search import search_papers
    papers = search_papers(TOPIC, cfg)
    print(f"검색 | {len(papers)}편")
    if not papers:
        raise ValueError("점검용 검색어에서 PDF 링크를 찾지 못했습니다.")
    for paper in papers:
        print(f"  {paper['title']} | {paper['pdf_url']}")
    if stage == 2:
        return
    from downloader import download_pdf
    paper = papers[0]
    path = download_pdf(paper, cfg)
    if not path.is_file() or b"%PDF-" not in path.read_bytes()[:1024]:
        raise ValueError("읽을 수 있는 PDF 파일을 저장했는지 확인하세요.")
    print(f"다운로드 | {path.relative_to(ROOT)} | {path.stat().st_size} bytes")
    if stage == 3:
        return
    from reader import read_pages
    pages = read_pages(path)
    for number, text in pages[:2]:
        print(f"PDF p.{number} | {len(text)}자 | {' '.join(text.split())[:65]}")
    if stage == 4:
        return
    if stage == 5:
        from provider import generate
        from page_chunks import split_pages
        chunk = split_pages(pages, cfg['chunk_chars'])[0]
        items = generate(chunk, cfg)
        if cfg['mode'] == 'practice' and not items:
            raise ValueError("검증된 연습용 항목을 얻지 못했습니다.")
        print(f"제공사 응답 | 근거 {len(items)}건")
        for item in items:
            print(f"  {item['kind']} (p.{item['page']}) | {item['text']}")
        return
    from summarizer import summarize
    summary = summarize(pages, cfg)
    print(f"논문 요약 | {summary['chunks']}묶음 | 검증된 항목 {len(summary['findings'])}건")
    for item in summary["findings"]:
        print(f"  {item['kind']} (p.{item['page']}) | {item['text']}")
    if stage == 6:
        return
    from report import save_report
    paper['local_pdf'] = path
    report = save_report(TOPIC, [(paper, summary)], cfg)
    if not report.is_file() or paper['title'] not in report.read_text(encoding='utf-8'):
        raise ValueError("보고서 파일과 논문 제목을 확인하세요.")
    print(f"보고서 | {report.relative_to(ROOT)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=int, choices=range(1, 9))
    stage = parser.parse_args().stage
    try:
        check(stage)
    except (ImportError, OSError, ValueError, RuntimeError, NameError, TypeError, SyntaxError) as error:
        raise SystemExit(f"단계 {stage} 확인 필요 | {type(error).__name__}: {error}") from None
    print(f"[{stage}/8] {FILES[stage-1]}.py 확인 완료")
