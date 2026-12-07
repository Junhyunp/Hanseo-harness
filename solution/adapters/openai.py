"""공식 openai API의 요청 구성과 응답 읽기."""
from .common import post_json, read_json, request_parts


def generate(pages, cfg):
    model, key, instructions, source = request_parts(pages, cfg, "OPENAI_API_KEY")
    response = post_json(
        "https://api.openai.com/v1/responses", {"Authorization": f"Bearer {key}"},
        {"model": model, "instructions": instructions, "input": "Source pages (JSON):\n" + source,
         "text": {"format": {"type": "json_object"}}, "max_output_tokens": 4096,
         "store": False}, "openai")
    if response.get("status") != "completed":
        raise RuntimeError("OpenAI 요약 미완료. 응답 상태와 출력 길이를 확인하세요.")
    text = "".join(
        part["text"] for item in response.get("output", []) if item.get("type") == "message"
        for part in item.get("content", []) if part.get("type") == "output_text"
    )
    return read_json(text)
