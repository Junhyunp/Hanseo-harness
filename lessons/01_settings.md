## 01. 설정 파일을 읽는 모듈

**0~3분**　|　새 파일　`classroom/settings.py`

각 모듈이 같은 설정을 읽을 수 있도록 파일에 적은 값을 파이썬 사전으로 가져옵니다.

입력은 config.toml이고 반환값은 cfg 사전입니다. 다음 모듈은 cfg에서 검색 경로와 최대 논문 수를 읽습니다.

### 파일 만들기

VS Code에서 `settings.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/01_settings.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    path = ROOT / "config.toml"
    with path.open("rb") as file:
        cfg = tomllib.load(file)
```

### 입력한 줄을 위에서부터 읽기

1. 현재 모듈이 있는 폴더 ROOT에 파일 이름을 이어 붙입니다. 이렇게 만든 경로는 실행 위치가 달라져도 같은 설정을 가리킵니다.
2. 파일을 읽기 전용 바이너리 모드로 엽니다. with가 끝나면 파일이 닫힙니다.
3. tomllib가 설정을 해석합니다. 예를 들어 max_papers는 정수 2, models는 제공사별 모델 이름을 담은 사전이 됩니다.

### 저장 후 실행

```bash
python check.py 1
```

**확인할 출력**　설정 | mode=practice | provider=openai | max_papers=2. 마지막에 [1/8] settings.py 확인 완료가 표시됩니다.

연습 모드, 선택한 제공사, 검색 문서 수를 설정 파일과 대조합니다.

**막히는 지점**　TOML 파일을 텍스트 모드로 열면 tomllib.load가 바이너리 파일을 요구합니다. 파일 열기 모드를 rb로 둡니다.

### 01 전체 코드  ·  settings.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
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
```

