## 05. 하나의 함수에서 세 API 선택

**13~17분**　|　새 파일　`classroom/provider.py`

같은 페이지를 어느 제공사에 보낼지 설정으로 정하고, 응답을 공통 형식으로 검증합니다.

페이지 묶음과 cfg를 받아 목적·방법·결과, 요약, 원문 쪽, 인용문이 담긴 항목 목록을 돌려줍니다. 다음 모듈은 여러 묶음의 결과를 합칩니다.

### 파일 만들기

VS Code에서 `provider.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/05_provider.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    name = "practice" if cfg["mode"] == "practice" else cfg["provider"]
    adapter = ADAPTERS[name]
    response = adapter(pages, cfg)
    return validate_findings(response, pages)
```

### 입력한 줄을 위에서부터 읽기

1. 연습 모드이면 practice를 선택합니다. live 모드에서는 설정에 적힌 openai, gemini, claude 중 하나를 선택합니다.
2. 이름을 열쇠로 사용해 사전에서 실제 호출할 함수를 얻습니다.
3. 선택된 함수에 같은 pages와 cfg를 전달합니다. 실제 공급자의 요청 형식 차이는 각 어댑터 안에서 처리합니다.
4. 응답 구조를 검사하고, 명시한 쪽에 인용 구절이 있는지 확인한 항목을 반환합니다. 인용이 원문과 맞지 않는 항목은 제외하고 `근거 확인 실패로 제외 N건`을 터미널에 남깁니다. 남은 항목이 하나도 없으면 오류로 알립니다. 한글 요약의 의미까지 맞는지는 원문과 다시 대조합니다.

### 저장 후 실행

```bash
python check.py 5
```

**확인할 출력**　제공사 응답 | 근거 3건. 마지막에 [5/8] provider.py 확인 완료가 표시됩니다.

연습용 원문에서 근거 항목이 반환되고 그 인용문이 해당 쪽에 있는지 확인합니다.

**막히는 지점**　practice 모드에서 provider만 바꾸면 연습 응답이 계속 나옵니다. 실제 공급자 비교는 live 모드와 fixture 출처를 함께 설정합니다.

### 05 전체 코드  ·  provider.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""같은 페이지 묶음을 설정에서 선택한 하나의 제공사에 보냅니다."""
from adapters import claude, gemini, openai, practice
from evidence import validate_findings

ADAPTERS = {
    "practice": practice.generate,
    "openai": openai.generate,
    "gemini": gemini.generate,
    "claude": claude.generate,
}


def generate(pages, cfg):
    """제공사별 응답을 근거가 확인된 공통 항목 목록으로 돌려줍니다."""
    # 수업 입력 시작
    name = "practice" if cfg["mode"] == "practice" else cfg["provider"]
    adapter = ADAPTERS[name]
    response = adapter(pages, cfg)
    return validate_findings(response, pages)
    # 수업 입력 끝
```

