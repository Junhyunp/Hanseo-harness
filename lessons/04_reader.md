## 04. PDF에서 페이지 번호와 텍스트 읽기

**10~13분**　|　새 파일　`classroom/reader.py`

추출한 텍스트에 쪽수를 붙여 사람이 나중에 보고서의 근거를 확인할 수 있게 합니다.

입력은 PDF 파일 경로입니다. 출력은 (1, 첫 페이지 텍스트), (2, 두 번째 페이지 텍스트) 같은 튜플의 목록입니다.

### 파일 만들기

VS Code에서 `reader.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 30분 실습에서는 `templates/04_reader.py.txt` 내용을 먼저 복사하고, 표시된 범위의 pass를 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append((number, text))
```

### 입력한 줄을 위에서부터 읽기

1. PdfReader로 파일을 열어 페이지 컬렉션에 접근합니다.
2. 추출한 결과를 순서대로 담을 빈 목록을 만듭니다.
3. 페이지마다 번호와 페이지 객체를 함께 얻습니다. PDF 파일의 첫 장을 1로 시작합니다.
4. 해당 쪽의 텍스트를 읽습니다. 값이 없으면 빈 문자열을 넣고 양끝 공백을 정리합니다.
5. 쪽 번호와 텍스트를 한 쌍으로 저장합니다. 비어 있는 페이지도 남겨 뒤 페이지의 번호를 유지합니다.

### 저장 후 실행

```bash
python check.py 4
```

**확인할 출력**　PDF p.1 과 PDF p.2의 글자 수와 텍스트 앞부분. 마지막에 [4/8] reader.py 확인 완료가 표시됩니다.

파일 기준 1쪽의 번호와 첫 문장을 원문 PDF에서 찾아봅니다.

**막히는 지점**　enumerate의 기본 시작값은 0입니다. start=1로 두어 PDF 뷰어의 첫 번째 페이지와 맞춥니다.

### 04 전체 코드  ·  reader.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""04. PDF의 한 페이지를 (페이지 번호, 텍스트) 한 쌍으로 만든다."""
from pypdf import PdfReader


def read_pages(path):
    # 수업 입력 시작
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append((number, text))
    # 수업 입력 끝
    if not any(text for _, text in pages):
        raise ValueError("읽을 수 있는 본문이 없습니다. 이미지형 PDF는 OCR이 필요합니다.")
    return pages
```

