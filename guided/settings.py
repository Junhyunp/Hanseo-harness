"""01. config.toml을 읽어 모든 모듈이 공유할 설정을 준비한다."""
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_settings():
    # 수업 입력 시작
    path = ROOT / "config.toml"
    with path.open("rb") as file:
        cfg = tomllib.load(file)
    # 수업 입력 끝
    validate_settings(cfg)
    return cfg


def validate_settings(cfg):
    options = {"mode": ("practice", "live"), "live_source": ("scholar", "arxiv", "fixture"),
               "provider": ("openai", "gemini", "claude")}
    for key, allowed in options.items():
        if cfg.get(key) not in allowed:
            raise ValueError(f"config.toml의 {key} 허용값: {', '.join(allowed)}")
    for key, low, high in (("max_papers", 1, 10), ("chunk_chars", 500, 50000),
                           ("max_chunks", 1, 100)):
        value = cfg.get(key)
        if type(value) is not int or not low <= value <= high:
            raise ValueError(f"{key}에는 {low}~{high}의 정수를 입력하세요.")
    models = cfg.get("models", {})
    if not isinstance(models, dict) or not isinstance(models.get(cfg["provider"]), str):
        raise ValueError("[models]에 해당 제공사의 모델 ID를 적어주세요.")
    if not models[cfg["provider"]].strip():
        raise ValueError("[models]에서 사용할 모델 ID를 확인하세요.")
    if not isinstance(cfg.get("instruction"), str):
        raise ValueError("instruction에 요약 지시문을 적어주세요.")


def uses_fixture(cfg):
    return cfg["mode"] == "practice" or cfg["live_source"] == "fixture"
