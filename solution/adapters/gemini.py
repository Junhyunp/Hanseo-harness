"""공식 gemini API의 요청 구성과 응답 읽기."""
from urllib.parse import quote
from .common import post_json, read_json, request_parts


def generate(pages, cfg):
    model, key, instructions, source = request_parts(pages, cfg, "GEMINI_API_KEY")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{quote(model, safe='')}:generateContent"
    response = post_json(
        url, {"x-goog-api-key": key},
        {"systemInstruction": {"parts": [{"text": instructions}]},
         "contents": [{"role": "user", "parts": [{"text": source}]}],
         "generationConfig": {"responseMimeType": "application/json", "maxOutputTokens": 4096}},
        "gemini")
    candidates = response.get("candidates", [])
    if not candidates or candidates[0].get("finishReason") != "STOP":
        raise RuntimeError("Gemini가 요약을 완료하지 않았습니다. 차단 또는 출력 길이를 확인하세요.")
    parts = candidates[0].get("content", {}).get("parts", [])
    text = "".join(part["text"] for part in parts if "text" in part and not part.get("thought"))
    return read_json(text)
