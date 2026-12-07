## 06. 긴 논문을 나눠 근거 통합

**17~21분**　|　새 파일　`classroom/summarizer.py`

논문 한 편을 글자 수에 맞춰 나눠 읽고, 구간별로 얻은 근거를 한데 모읍니다.

페이지 목록과 cfg에서 검증된 findings와 처리 범위, 경고를 함께 만듭니다. 보고서에는 처리하지 못한 구간도 표시할 수 있습니다.

### 파일 만들기

VS Code에서 `summarizer.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/06_summarizer.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    selected = chunks[:cfg["max_chunks"]]
    for chunk in selected:
        findings.extend(generate(chunk, cfg))
    accepted = combine_findings(findings)
```

### 입력한 줄을 위에서부터 읽기

1. 구간 전체에서 설정의 max_chunks까지 선택합니다. 초과분은 뒤의 coverage에서 부분 처리로 기록합니다.
2. 선택한 페이지 묶음을 하나씩 꺼냅니다.
3. 현재 구간을 생성 함수에 보내고, 검증된 여러 항목을 findings에 이어 붙입니다.
4. 같은 항목 종류에서 인용문이 중복되는 경우를 정리하고 목적·방법·결과별로 보존할 항목을 고릅니다.

### 저장 후 실행

```bash
python check.py 6
```

**확인할 출력**　논문 요약 | 1묶음 | 검증된 항목 3건. 마지막에 [6/8] summarizer.py 확인 완료가 표시됩니다.

한 편에서 어느 쪽을 몇 개 묶음으로 읽었고, 목적·방법·결과 중 무엇을 찾았는지 확인합니다.

**막히는 지점**　extend 대신 append를 쓰면 항목 목록 안에 또 다른 목록이 들어갑니다. combine_findings가 개별 항목을 읽을 수 있는 구조로 유지합니다.

### 06 전체 코드  ·  summarizer.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""논문 한 편을 구간별로 요약하고, 전체 논문의 목적·방법·결과를 합칩니다."""
from evidence import combine_findings
from page_chunks import coverage, split_pages
from provider import generate


def summarize(pages, cfg):
    chunks = split_pages(pages, cfg["chunk_chars"])
    findings = []
    # 수업 입력 시작
    selected = chunks[:cfg["max_chunks"]]
    for chunk in selected:
        findings.extend(generate(chunk, cfg))
    accepted = combine_findings(findings)
    # 수업 입력 끝
    result = coverage(pages, chunks, selected)
    result["findings"] = accepted
    if not accepted:
        result["warnings"].append("처리한 본문에서 근거를 확인한 요약 항목이 없습니다.")
    return result
```

