"""실행 예: python main.py "drone object tracking" """

import argparse
import sys
from time import perf_counter

from downloader import download_pdf
from reader import read_pages
from report import save_report
from search import search_papers
from settings import load_settings
from summarizer import summarize


def process_paper(paper, cfg):
    """한 편의 링크를 PDF 파일, 페이지 목록, 검증된 요약 순서로 변환한다."""
    # 수업 입력 시작
    path = download_pdf(paper, cfg)
    pages = read_pages(path)
    summary = summarize(pages, cfg)
    paper["local_pdf"] = path
    return paper, summary
    # 수업 입력 끝


def run(keyword):
    started = perf_counter()
    cfg = load_settings()
    papers = search_papers(keyword, cfg)
    print(f"검색 결과 {len(papers)}편 · {perf_counter() - started:.1f}초")

    results = []
    failures = []
    for index, paper in enumerate(papers, 1):
        print(f"[{index}/{len(papers)}] {paper['title']}", flush=True)
        paper_started = perf_counter()
        try:
            collected, summary = process_paper(paper, cfg)
        except (OSError, ValueError, RuntimeError) as error:
            failures.append((paper, str(error)))
            print(f"  처리 실패 · {error}", file=sys.stderr)
            continue
        results.append((collected, summary))
        print(f"  근거 {len(summary['findings'])}건 · {perf_counter() - paper_started:.1f}초")

    path = save_report(keyword, results, cfg, failures)
    print(f"처리 완료 {len(results)}편 · 실패 {len(failures)}편 · 총 {perf_counter() - started:.1f}초")
    print(f"보고서 {path}")
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keyword", help="띄어쓰기가 있는 검색어는 큰따옴표로 감싸세요.")
    try:
        sys.exit(run(parser.parse_args().keyword))
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"실행 중단 · {error}")
