"""외부 API를 사용하지 않고 직접 만든 어댑터의 요청과 응답 읽기를 점검한다."""
import argparse
import importlib
import json
import os
from unittest.mock import patch

from settings import load_settings

PAGE = [(1, "The tracker recovered 18 of 24 interrupted tracks.")]
FINDING = {"kind": "결과", "page": 1, "text": "추적 24건 중 18건을 복구했다.",
           "quote": "recovered 18 of 24 interrupted tracks"}
TEXT = json.dumps({"findings": [FINDING]}, ensure_ascii=False)
CASES = {
    "openai": ("OPENAI_API_KEY", "Authorization", "input", "/v1/responses",
               {"status": "completed", "output": [{"type": "message", "content": [
                   {"type": "output_text", "text": TEXT}]}]}),
    "gemini": ("GEMINI_API_KEY", "x-goog-api-key", "contents", ":generateContent",
               {"candidates": [{"finishReason": "STOP", "content": {"parts": [{"text": TEXT}]}}]}),
    "claude": ("ANTHROPIC_API_KEY", "x-api-key", "messages", "/v1/messages",
               {"stop_reason": "end_turn", "content": [{"type": "text", "text": TEXT}]}),
}


def check(name):
    key_var, header, input_field, url_part, response = CASES[name]
    cfg = load_settings()
    cfg.update(mode="live", provider=name)
    module = importlib.import_module("adapters." + name)
    with patch.dict(os.environ, {key_var: "offline-test-value"}), \
            patch.object(module, "post_json", return_value=response) as post:
        result = module.generate(PAGE, cfg)
    post.assert_called_once()
    url, headers, body, service = post.call_args.args
    assert service == name and url_part in url, "제공사와 엔드포인트 확인"
    assert "offline-test-value" in headers[header], "인증 헤더 확인"
    assert input_field in body, "본문 필드 확인"
    assert PAGE[0][1] in json.dumps(body[input_field], ensure_ascii=False), "본문 전달 확인"
    assert result == {"findings": [FINDING]}, "응답 텍스트 해석 확인"
    print(f"{name} | {input_field} 전달 → 요약 JSON 읽기 완료 (모의 응답, 외부 호출 0회)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=CASES)
    check(parser.parse_args().provider)
