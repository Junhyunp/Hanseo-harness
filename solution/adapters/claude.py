"""공식 claude API의 요청 구성과 응답 읽기."""
from .common import post_json, read_json, request_parts


def generate(pages, cfg):
    model, key, instructions, source = request_parts(pages, cfg, "ANTHROPIC_API_KEY")
    response = post_json(
        "https://api.anthropic.com/v1/messages",
        {"x-api-key": key, "anthropic-version": "2023-06-01"},
        {"model": model, "max_tokens": 4096, "system": instructions,
         "messages": [{"role": "user", "content": source}]}, "claude")
    if response.get("stop_reason") != "end_turn":
        raise RuntimeError("Claude가 요약을 완료하지 않았습니다. 출력 길이와 응답 상태를 확인하세요.")
    text = "".join(part["text"] for part in response.get("content", []) if part.get("type") == "text")
    return read_json(text)
