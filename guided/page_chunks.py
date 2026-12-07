"""모델에 보낼 텍스트 길이를 제한하면서 PDF 쪽 번호를 보존합니다."""


def split_pages(pages, budget):
    if budget <= 0:
        raise ValueError("chunk_chars는 양수여야 합니다.")
    chunks = []
    chunk = []
    used = 0
    for number, text in pages:
        while text:
            if used and len(text) > budget - used:
                chunks.append(chunk)
                chunk, used = [], 0
            length = min(budget, len(text))
            if len(text) > budget:
                space = text.rfind(" ", budget // 2, budget)
                if space > 0:
                    length = space
            chunk.append((number, text[:length]))
            used += length
            text = text[length:].lstrip()
    if chunk:
        chunks.append(chunk)
    return chunks


def coverage(pages, chunks, selected):
    included = sorted({number for chunk in selected for number, text in chunk})
    warnings = []
    empty = [str(n) for n, text in pages if not text.strip()]
    if empty:
        warnings.append("읽을 수 있는 텍스트가 없는 쪽: " + ", ".join(empty))
    if len(selected) < len(chunks):
        warnings.append(f"부분 요약: 전체 {len(chunks)}개 본문 묶음 중 앞 {len(selected)}개를 처리했습니다. "
                        "마지막 입력 페이지도 일부분만 포함될 수 있습니다.")
    return {"pages": len(pages), "processed_pages": included, "chunks": len(selected), "warnings": warnings}
