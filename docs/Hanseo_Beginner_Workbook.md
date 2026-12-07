# 처음 만드는 논문 수집·요약 프로그램

**한서대학교 마이스터과정  ·  입문자 실습 교재**　|　2026년 12월 8일

오늘은 “드론 객체 추적”을 입력하면 컴퓨터가 관련 논문 두 편을 찾아 PDF를 저장하고, 쪽수가 붙은 한국어 보고서를 만드는 과정을 따라갑니다. 강사와 같은 파일을 받아 같은 결과를 확인한 다음 세 곳의 코드를 직접 고칩니다.

### 수업에 들어가기 전

1. 노트북에서 Git, Python 3.11 이상, VS Code를 준비합니다. Git은 강사가 배포한 파일을 통째로 받아오는 프로그램입니다. Python은 작성한 코드를 실행하고, VS Code는 코드를 열고 편집하는 도구입니다.
2. 강사가 공유한 GitHub 저장소 페이지를 브라우저에서 엽니다. 저장소는 이번 수업의 코드와 연습용 문서를 정리해 둔 공간입니다.
3. 수업용 저장소는 공개 저장소이므로 로그인이나 초대 없이 바로 복제할 수 있습니다. 실습 첫 5분에 강사와 함께 복제부터 패키지 설치까지 진행합니다.

### 노트북에서 사용할 폴더

| 폴더 | 언제 열까요? | 무엇을 할까요? |
| --- | --- | --- |
| guided/ | 오늘의 30분 수업 | 제공된 파일에서 검색·PDF 읽기·요약 연결 코드를 직접 입력 |
| classroom/ | 여덟 모듈 전체를 만드는 수업과 복습 | 파일을 하나씩 생성하고 설정부터 보고서까지 단계별로 점검 |
| templates/ | 새 파일의 뼈대가 필요할 때 | 각 파일의 기본 코드와 직접 작성할 위치 확인 |
| solution/ | 작성한 코드가 멈췄을 때 | 동일 파일의 완성 코드와 들여쓰기·변수 이름 비교 |

### 처음 보는 용어

**폴더**는 파일을 모은 장소, **모듈**은 특정 일을 맡는 Python 파일입니다. **함수**는 이름을 붙여 다시 부를 수 있는 코드 묶음입니다. **터미널**은 명령을 입력하고 실행 결과를 읽는 창입니다. VS Code 상단에서 터미널 → 새 터미널을 누르면 열립니다.

## 01   GitHub에서 강의 프로젝트 복제하기

브라우저의 저장소에서 초록색 **Code** 버튼을 누릅니다. **Local → HTTPS** 탭을 선택하고 주소 오른쪽의 복사 아이콘을 누릅니다. 수업용 공개 저장소 이름은 Junhyunp/Hanseo-harness입니다. GitHub 계정이 없어도 페이지와 자료를 볼 수 있고 바로 복제할 수 있습니다.

### 1. 파일을 받을 위치에서 터미널 열기

Windows에서는 작업할 폴더에서 PowerShell을 열고, macOS·Linux에서는 터미널을 연 뒤 작업할 폴더로 이동합니다. 다음 명령으로 git이 실행되는지 확인합니다.

```bash
git --version
```

### 2. 복사한 주소로 clone 실행

강사가 배포한 저장소가 Junhyunp/Hanseo-harness이면 아래 명령을 사용합니다. 주소가 다르면 첫 줄의 URL만 방금 복사한 주소로 바꿉니다. 명령을 실행하면 내 컴퓨터에 Hanseo-harness 폴더가 생깁니다. 한 줄씩 입력하고 Enter를 누릅니다.

```bash
git clone https://github.com/Junhyunp/Hanseo-harness.git
cd Hanseo-harness
code .
```

Windows PowerShell에서는 아래처럼 URL을 변수로 받아도 됩니다. 첫 줄을 실행하면 나타나는 입력 칸에 복사한 URL을 붙여 넣습니다. 이미 위 명령을 실행했다면 이 단계는 건너뜁니다.

```powershell
$repo = Read-Host "GitHub HTTPS URL"
git clone $repo Hanseo-harness
cd Hanseo-harness
code .
```

### 3. 화면 확인

VS Code 왼쪽 탐색기에 **guided, classroom, templates, solution**이 함께 보이면 성공입니다. code 명령을 찾지 못하면 VS Code의 **파일 → 폴더 열기**에서 내려받은 Hanseo-harness를 선택합니다.

**복제가 이미 끝났다면** 기존 폴더를 엽니다. Repository not found가 표시되면 주소의 철자(Junhyunp/Hanseo-harness)가 올바른지 확인합니다.

## 02   프로젝트에서 사용할 Python 준비하기

VS Code에서 **터미널 → 새 터미널**을 엽니다. 다음 명령은 guided와 classroom이 함께 보이는 **Hanseo-harness 최상위 폴더**에서 실행합니다. 가상환경은 이번 수업에서만 사용할 Python과 패키지를 모아 두는 폴더입니다.

### Windows PowerShell

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

py 명령을 찾을 수 없다는 오류가 나오면 앞의 두 줄 대신 python --version과 python -m venv .venv를 실행합니다.

활성화 스크립트가 제한되면 VS Code에서 Ctrl+Shift+P → Python: Select Interpreter를 열어 이 프로젝트의 .venv를 선택합니다. 또는 아래 설치와 실행에서 python 대신 프로젝트 루트 기준 .\.venv\Scripts\python.exe를 사용합니다. guided 또는 classroom으로 이동한 뒤에는 ..\.venv\Scripts\python.exe입니다.

### macOS · Linux

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

### 두 환경 공통

위에서 선택한 Python 버전이 3.11 이상인지 확인합니다. pypdf는 PDF의 페이지를 읽는 도구입니다. 실습 저장소 안의 설치 파일을 사용합니다.

```bash
python -m pip install --no-index --find-links classroom/wheels -r classroom/requirements.txt
python -c "import pypdf; print(pypdf.__version__)"
```

버전 번호가 출력되면 설치가 끝났습니다. 새 터미널을 열었을 때에는 같은 가상환경을 선택합니다. 아래에서 입력할 python 명령은 방금 준비한 환경을 사용합니다.

### 5~9분   완성본으로 먼저 결과 보기

터미널을 프로젝트 상위 폴더에 둔 채 첫 명령을 실행합니다. solution/output/report.md를 열어 한국어 결과와 원문 인용, PDF 쪽수를 확인합니다. 이제 guided 폴더로 이동해 같은 결과를 만들 코드를 직접 작성합니다.

```bash
python solution/main.py "drone object tracking"
cd guided
python check.py 1
```

mode=practice가 보이면 로컬 실습 모드입니다. 이 모드에서는 내 컴퓨터의 연습 서버에 검색과 다운로드 요청을 실제로 보내고, 준비된 요약 응답을 읽습니다. 인터넷에 공개된 논문과 실제 모델은 부록의 live 설정에서 사용합니다.

## 30분 실습  ·  검색하고, 읽고, 요약하기

이후 터미널은 guided에 둡니다. 왼쪽 탐색기에서 파일을 선택하고, “수업 입력 시작”과 “수업 입력 끝” 사이에 다음 장의 코드를 입력한 뒤 Ctrl+S로 저장합니다. macOS의 저장 단축키는 Command+S입니다.

| 시간 | 함께 할 일 | 완료 기준 |
| --- | --- | --- |
| 0~5분 | 공개 저장소 복제, VS Code 열기, 가상환경 및 wheel 설치 | pypdf의 버전 번호 확인 |
| 5~9분 | solution/main.py로 강사의 완성 프로그램 실행 | 드론 논문 2편과 근거가 붙은 보고서 열기 |
| 9~23분 | guided에서 검색, PDF 읽기, 요약 공급자 선택 코드 입력 | check.py 2, 4, 5 단계 통과 |
| 23~30분 | guided/main.py로 두 주제 실행 및 보고서 대조 | 원문 인용과 쪽수를 PDF에서 확인 |

### 어떤 데이터가 흐를까요?

**검색어** → 논문 두 편의 **PDF 주소** → **내려받은 PDF** → **쪽 번호와 본문** → **원문 근거가 딸린 한국어 요약** → **보고서 파일**. 앞 단계의 결과를 다음 함수에 건네는 것이 파이프라인입니다.

guided에서 설정·다운로드·긴 문서 처리·보고서 작성·전체 실행을 맡는 다섯 모듈은 제공됩니다. 직접 작성한 세 모듈도 이들과 연결되어 완성된 프로그램에서 실행됩니다. 다섯 파일의 전체 구현은 뒤의 classroom 경로에서 한 파일씩 따라갑니다.

## 30분 실습 A   검색어를 PDF 링크 목록으로 변환

**열 파일**　`guided/search.py`

검색어를 URL에 넣어 목록을 요청하고, 응답에서 논문마다 하나씩 있는 entry를 꺼냅니다. keyword와 cfg를 받으면 id, title, url, pdf_url이 있는 사전 목록을 돌려줍니다. 다음 모듈은 이 중 pdf_url을 방문합니다.

### 코드 입력

파일에서 수업 입력 표시를 찾습니다. 표시 사이의 임시 줄을 다음 코드로 교체합니다. 들여쓰기를 유지하고 파일을 저장합니다.

```python
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
```

### 각 줄이 하는 일

1. 각 단어 앞에 all:을 붙이고 AND로 연결합니다. 세 단어를 포함한 문서를 찾으려는 검색식입니다.
2. 검색식과 건수를 URL 쿼리 문자열로 인코딩합니다. 공백이나 콜론도 전송 가능한 형태로 바뀝니다.
3. 완성한 주소에 요청을 보내 검색 응답 바이트를 받습니다. 연습 모드에서는 자기 노트북의 HTTP 서버에 접속합니다.
4. 응답 XML을 파이썬에서 순회할 수 있는 트리로 읽습니다.
5. 루트 아래 entry 목록을 꺼냅니다. 이어지는 parse_entry가 각 항목의 PDF 링크를 골라 사전으로 정리합니다.

### 저장 후 확인

```bash
python check.py 2
```

**화면에서 볼 것**　연습 검색어에서 발견한 두 편의 제목과 PDF 링크를 확인합니다. 이 시점의 결과는 내려받을 주소입니다.

**막히는 지점**　Atom 응답은 XML 네임스페이스를 씁니다. a:entry와 NS를 함께 써야 논문 항목을 찾을 수 있습니다.

## 30분 실습 B   PDF에서 페이지 번호와 텍스트 읽기

**열 파일**　`guided/reader.py`

추출한 텍스트에 쪽수를 붙여 사람이 나중에 보고서의 근거를 확인할 수 있게 합니다. 입력은 PDF 파일 경로입니다. 출력은 (1, 첫 페이지 텍스트), (2, 두 번째 페이지 텍스트) 같은 튜플의 목록입니다.

### 코드 입력

파일에서 수업 입력 표시를 찾습니다. 표시 사이의 임시 줄을 다음 코드로 교체합니다. 들여쓰기를 유지하고 파일을 저장합니다.

```python
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append((number, text))
```

### 각 줄이 하는 일

1. PdfReader로 파일을 열어 페이지 컬렉션에 접근합니다.
2. 추출한 결과를 순서대로 담을 빈 목록을 만듭니다.
3. 페이지마다 번호와 페이지 객체를 함께 얻습니다. PDF 파일의 첫 장을 1로 시작합니다.
4. 해당 쪽의 텍스트를 읽습니다. 값이 없으면 빈 문자열을 넣고 양끝 공백을 정리합니다.
5. 쪽 번호와 텍스트를 한 쌍으로 저장합니다. 비어 있는 페이지도 남겨 뒤 페이지의 번호를 유지합니다.

### 저장 후 확인

```bash
python check.py 4
```

**화면에서 볼 것**　파일 기준 1쪽의 번호와 첫 문장을 원문 PDF에서 찾아봅니다.

**막히는 지점**　enumerate의 기본 시작값은 0입니다. start=1로 두어 PDF 뷰어의 첫 번째 페이지와 맞춥니다.

## 30분 실습 C   하나의 함수에서 세 API 선택

**열 파일**　`guided/provider.py`

같은 페이지를 어느 제공사에 보낼지 설정으로 정하고, 응답을 공통 형식으로 검증합니다. 페이지 묶음과 cfg를 받아 목적·방법·결과, 요약, 원문 쪽, 인용문이 담긴 항목 목록을 돌려줍니다. 다음 모듈은 여러 묶음의 결과를 합칩니다.

### 코드 입력

파일에서 수업 입력 표시를 찾습니다. 표시 사이의 임시 줄을 다음 코드로 교체합니다. 들여쓰기를 유지하고 파일을 저장합니다.

```python
    name = "practice" if cfg["mode"] == "practice" else cfg["provider"]
    adapter = ADAPTERS[name]
    response = adapter(pages, cfg)
    return validate_findings(response, pages)
```

### 각 줄이 하는 일

1. 연습 모드이면 practice를 선택합니다. live 모드에서는 설정에 적힌 openai, gemini, claude 중 하나를 선택합니다.
2. 이름을 열쇠로 사용해 사전에서 실제 호출할 함수를 얻습니다.
3. 선택된 함수에 같은 pages와 cfg를 전달합니다. 실제 공급자의 요청 형식 차이는 각 어댑터 안에서 처리합니다.
4. 응답 구조를 검사하고, 명시한 쪽에 인용 구절이 있는지 확인한 항목을 반환합니다. 인용이 원문과 맞지 않는 항목은 제외하고 `근거 확인 실패로 제외 N건`을 터미널에 남깁니다. 남은 항목이 하나도 없으면 오류로 알립니다. 한글 요약의 의미까지 맞는지는 원문과 다시 대조합니다.

### 저장 후 확인

```bash
python check.py 5
```

**화면에서 볼 것**　연습용 원문에서 근거 항목이 반환되고 그 인용문이 해당 쪽에 있는지 확인합니다.

**막히는 지점**　practice 모드에서 provider만 바꾸면 연습 응답이 계속 나옵니다. 실제 공급자 비교는 live 모드와 fixture 출처를 함께 설정합니다.

## 실습 마무리   보고서를 열고 주제 바꾸기

터미널이 guided 폴더인지 확인하고 아래 명령을 실행합니다. 띄어쓰기가 있는 영어 검색어는 큰따옴표로 묶어 하나의 입력으로 전달합니다.

```bash
python main.py "drone object tracking"
```

1. 터미널에서 처리 완료 2편과 보고서 경로를 확인합니다.
2. VS Code 왼쪽 탐색기에서 guided/output/report.md를 엽니다. 파일을 오른쪽 클릭해 미리보기를 선택하면 표기된 링크와 글머리표를 읽을 수 있습니다.
3. 결과 하나를 고르고 PDF 쪽 번호와 영어 인용을 대조합니다. 예를 들어 원문의 18/24가 요약에서도 같은 단위와 맥락으로 남았는지 확인합니다.
4. 아래 명령으로 예지보전 주제를 실행합니다. 보고서 제목과 문서 수가 예지보전 문서 한 편으로 바뀌면 완료입니다.

```bash
python main.py "predictive maintenance"
```

처음 보고서를 보관하려면 두 번째 검색 전에 다른 이름으로 복사합니다. output/report.md는 가장 최근 실행 결과를 담습니다.

### 여덟 모듈 전체를 직접 만들 때

프로젝트를 다시 복제할 필요가 없습니다. 같은 터미널에서 아래 명령으로 classroom으로 이동합니다. 이후의 모든 단계는 classroom에 새 파일을 만들어 진행합니다. 전체 과정은 개인 속도로 진행할 수 있습니다.

```bash
cd ../classroom
```

## 전체 구현  ·  작업 순서와 첫 설정

이제부터는 classroom에서 config.toml과 여덟 Python 파일을 직접 만듭니다. 각 장의 전체 코드를 위에서부터 입력하고, 단계 확인 명령을 통과하면 다음 파일로 이동합니다. templates는 VS Code의 상위 탐색기에서 열 수 있습니다.

| 단계 | 새 파일 | 이번에 만드는 결과 |
| --- | --- | --- |
| 1 | settings.py | 설정 파일을 읽는 모듈 |
| 2 | search.py | 검색어를 PDF 링크 목록으로 변환 |
| 3 | downloader.py | 원문 링크를 따라 PDF 저장 |
| 4 | reader.py | PDF에서 페이지 번호와 텍스트 읽기 |
| 5 | provider.py | 하나의 함수에서 세 API 선택 |
| 6 | summarizer.py | 긴 논문을 나눠 근거 통합 |
| 7 | report.py | 근거 페이지가 열리는 보고서 만들기 |
| 8 | main.py | 한 명령으로 검색부터 요약까지 실행 |

### 새 파일  ·  config.toml

classroom/config.toml을 만들고 다음 설정을 입력합니다. 같은 내용을 templates/00_config.toml.txt에서 복사해도 됩니다. 파일을 저장한 뒤 다음 장에서 여는 코드를 작성합니다.

```toml
# Python 3.11 이상. VS Code에서 이 파일을 저장한 후 main.py를 다시 실행합니다.
mode = "practice"          # practice: 로컬 HTTP 수집 + 저장된 예시 요약 | live: 실제 모델 호출
provider = "openai"        # openai | gemini | claude
live_source = "scholar"    # scholar: Google Scholar(SerpApi) | arxiv: arXiv | fixture: 수업용 PDF
max_papers = 2
chunk_chars = 14000        # 한 번의 요약 요청에 넣을 최대 본문 글자 수
max_chunks = 6             # 논문당 최대 본문 묶음. 제한에 걸리면 보고서에 표시
instruction = "연구 목적, 방법, 주요 결과를 한국어로 간결하게 설명하세요."

[models]
openai = "gpt-5.4-mini"
gemini = "gemini-3.5-flash-lite"
claude = "claude-haiku-5-5"
```

mode는 요약을 재현할지 실제 모델을 호출할지 결정합니다. live_source는 live 모드에서 어디에서 수집할지 결정합니다. scholar는 SerpApi를 통한 Google Scholar, arxiv는 arXiv, fixture는 교육용 PDF입니다. [models] 아래에는 각 제공사에 전송할 모델 ID를 둡니다.

### 제공된 기초 코드

check.py와 로컬 HTTP 서버, fixtures, net_utils.py, evidence.py, page_chunks.py, adapters 폴더는 classroom에 함께 배포됩니다. 예를 들어 evidence.py에는 인용한 구절이 해당 페이지에 실제로 있는지 확인하는 검증 코드가 들어 있습니다. 실습 초기부터 이 파일들의 소스를 열어 볼 수 있습니다.

## 01. 설정 파일을 읽는 모듈

**여덟 모듈 전체 구현**　|　새 파일　`classroom/settings.py`

각 모듈이 같은 설정을 읽을 수 있도록 파일에 적은 값을 파이썬 사전으로 가져옵니다.

입력은 config.toml이고 반환값은 cfg 사전입니다. 다음 모듈은 cfg에서 검색 경로와 최대 논문 수를 읽습니다.

### 파일 만들기

VS Code에서 `settings.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/01_settings.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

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

## 02. 검색어를 PDF 링크 목록으로 변환

**여덟 모듈 전체 구현**　|　새 파일　`classroom/search.py`

검색어를 URL에 넣어 목록을 요청하고, 응답에서 논문마다 하나씩 있는 entry를 꺼냅니다.

keyword와 cfg를 받으면 id, title, url, pdf_url이 있는 사전 목록을 돌려줍니다. 다음 모듈은 이 중 pdf_url을 방문합니다.

### 파일 만들기

VS Code에서 `search.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/02_search.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
```

### 입력한 줄을 위에서부터 읽기

1. 각 단어 앞에 all:을 붙이고 AND로 연결합니다. 세 단어를 포함한 문서를 찾으려는 검색식입니다.
2. 검색식과 건수를 URL 쿼리 문자열로 인코딩합니다. 공백이나 콜론도 전송 가능한 형태로 바뀝니다.
3. 완성한 주소에 요청을 보내 검색 응답 바이트를 받습니다. 연습 모드에서는 자기 노트북의 HTTP 서버에 접속합니다.
4. 응답 XML을 파이썬에서 순회할 수 있는 트리로 읽습니다.
5. 루트 아래 entry 목록을 꺼냅니다. 이어지는 parse_entry가 각 항목의 PDF 링크를 골라 사전으로 정리합니다.

### 저장 후 실행

```bash
python check.py 2
```

**확인할 출력**　검색 | 2편. 마지막에 [2/8] search.py 확인 완료가 표시됩니다.

연습 검색어에서 발견한 두 편의 제목과 PDF 링크를 확인합니다. 이 시점의 결과는 내려받을 주소입니다.

**막히는 지점**　Atom 응답은 XML 네임스페이스를 씁니다. a:entry와 NS를 함께 써야 논문 항목을 찾을 수 있습니다.

### 02 전체 코드  ·  search.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""02. 검색어로 Atom 목록을 요청하고 PDF 링크를 찾는다."""
import re
from urllib.parse import urlencode, urlparse
from xml.etree import ElementTree as ET

from net_utils import get_feed, arxiv_https, search_scholar
from practice_server import ATOM, start_practice_server
from settings import uses_fixture

NS = {"a": ATOM}


def search_papers(keyword, cfg):
    terms = re.findall(r"[\w-]+", keyword)
    if not terms:
        raise ValueError("검색어를 한 단어 이상 입력하세요.")
    local = uses_fixture(cfg)
    if not local and cfg["live_source"] == "scholar":
        return search_scholar(keyword, cfg)
    endpoint = start_practice_server() + "/api/query" if local else "https://export.arxiv.org/api/query"
    # 수업 입력 시작
    query = " AND ".join("all:" + word for word in terms)
    params = urlencode({"search_query": query, "max_results": cfg["max_papers"]})
    xml = get_feed(endpoint + "?" + params, local)
    root = ET.fromstring(xml)
    entries = root.findall("a:entry", NS)
    # 수업 입력 끝
    if root.tag != f"{{{ATOM}}}feed":
        raise ValueError("검색 서버에서 논문 목록 형식의 응답을 받지 못했습니다.")
    papers = []
    for entry in entries:
        paper = parse_entry(entry, local)
        if paper is not None:
            papers.append(paper)
    return papers[:cfg["max_papers"]]


def parse_entry(entry, local):
    source = entry.findtext("a:id", "", NS).strip()
    if "/api/errors" in source:
        raise ValueError("검색 서버가 오류를 반환했습니다. 검색어를 확인하세요.")
    link = entry.find("a:link[@title='pdf']", NS)
    if not source or link is None or not link.get("href"):
        return None
    pdf_url = link.get("href")
    if not local:
        source, pdf_url = arxiv_https(source), arxiv_https(pdf_url)
    paper_id = urlparse(source).path.removeprefix("/abs/")
    title = " ".join(entry.findtext("a:title", "", NS).split())
    return {"id": paper_id, "title": title, "url": source, "pdf_url": pdf_url}
```

## 03. 원문 링크를 따라 PDF 저장

**여덟 모듈 전체 구현**　|　새 파일　`classroom/downloader.py`

검색 결과에서 얻은 URL에 두 번째 HTTP 요청을 보내고, PDF가 맞는지 확인한 뒤 디스크에 기록합니다.

paper와 cfg를 받아 저장된 파일의 Path를 돌려줍니다. 다음 모듈은 이 경로를 PdfReader에 전달합니다.

### 파일 만들기

VS Code에서 `downloader.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/03_downloader.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    url = paper["pdf_url"]
    data = fetch_bytes(url, local, limit=40 * 1024**2)
    if not is_pdf(data):
        raise ValueError("서버 응답에서 읽을 수 있는 PDF를 찾지 못했습니다.")
    save_bytes(target, data)
```

### 입력한 줄을 위에서부터 읽기

1. 논문 사전에서 PDF 파일을 직접 가리키는 주소를 읽습니다.
2. 주소에서 원문 바이트를 받습니다. 실습에서는 파일 하나의 크기를 40 MiB까지 허용합니다.
3. 응답을 PDF로 열어볼 수 있는지 검사합니다.
4. 서버가 오류 페이지 등을 보내면 이유를 남기고 현재 문서 처리를 멈춥니다.
5. 검사를 통과한 바이트를 target에 저장합니다. 함수 끝에서 돌려주는 target이 다음 단계의 입력입니다.

### 저장 후 실행

```bash
python check.py 3
```

**확인할 출력**　다운로드 | downloads/practice 안의 PDF 파일명과 크기. 마지막에 [3/8] downloader.py 확인 완료가 표시됩니다.

검색 목록의 첫 PDF가 downloads 아래 만들어지는지 보고, 파일을 열어 실제 페이지를 확인합니다.

**막히는 지점**　논문 소개 주소 url과 원문 파일 주소 pdf_url은 용도가 다릅니다. 소개 페이지의 HTML은 PDF 검사에서 걸러집니다.

### 03 전체 코드  ·  downloader.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""03. 검색한 논문의 pdf_url을 방문해 PDF 원문을 파일로 저장한다."""
import re
from io import BytesIO

from pypdf import PdfReader
from pypdf.errors import PyPdfError
from net_utils import fetch_bytes, save_bytes
from settings import ROOT, uses_fixture


def download_pdf(paper, cfg):
    local = uses_fixture(cfg)
    dataset = "practice" if local else cfg["live_source"]
    file_id = re.sub(r"[^a-zA-Z0-9._-]", "_", paper["id"])
    target = ROOT / "downloads" / dataset / (file_id + ".pdf")
    if target.is_file() and is_pdf(target.read_bytes()):
        return target
    # 수업 입력 시작
    url = paper["pdf_url"]
    data = fetch_bytes(url, local, limit=40 * 1024**2)
    if not is_pdf(data):
        raise ValueError("서버 응답에서 읽을 수 있는 PDF를 찾지 못했습니다.")
    save_bytes(target, data)
    # 수업 입력 끝
    return target


def is_pdf(data):
    if b"%PDF-" not in data[:1024]:
        return False
    try:
        return len(PdfReader(BytesIO(data)).pages) > 0
    except (PyPdfError, ValueError, KeyError, IndexError, TypeError):
        return False
```

## 04. PDF에서 페이지 번호와 텍스트 읽기

**여덟 모듈 전체 구현**　|　새 파일　`classroom/reader.py`

추출한 텍스트에 쪽수를 붙여 사람이 나중에 보고서의 근거를 확인할 수 있게 합니다.

입력은 PDF 파일 경로입니다. 출력은 (1, 첫 페이지 텍스트), (2, 두 번째 페이지 텍스트) 같은 튜플의 목록입니다.

### 파일 만들기

VS Code에서 `reader.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/04_reader.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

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

## 05. 하나의 함수에서 세 API 선택

**여덟 모듈 전체 구현**　|　새 파일　`classroom/provider.py`

같은 페이지를 어느 제공사에 보낼지 설정으로 정하고, 응답을 공통 형식으로 검증합니다.

페이지 묶음과 cfg를 받아 목적·방법·결과, 요약, 원문 쪽, 인용문이 담긴 항목 목록을 돌려줍니다. 다음 모듈은 여러 묶음의 결과를 합칩니다.

### 파일 만들기

VS Code에서 `provider.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/05_provider.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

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

## 06. 긴 논문을 나눠 근거 통합

**여덟 모듈 전체 구현**　|　새 파일　`classroom/summarizer.py`

논문 한 편을 글자 수에 맞춰 나눠 읽고, 구간별로 얻은 근거를 한데 모읍니다.

페이지 목록과 cfg에서 검증된 findings와 처리 범위, 경고를 함께 만듭니다. 보고서에는 처리하지 못한 구간도 표시할 수 있습니다.

### 파일 만들기

VS Code에서 `summarizer.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/06_summarizer.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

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

## 07. 근거 페이지가 열리는 보고서 만들기

**여덟 모듈 전체 구현**　|　새 파일　`classroom/report.py`

결론 옆에 쪽 링크를 달고, 아래에는 원문 표현을 남겨 읽는 사람이 즉시 비교할 수 있게 합니다.

입력은 문서 정보와 요약의 쌍입니다. 반환값은 최신 output/report.md의 경로입니다. 같은 실행에서 모드·제공사별 사본도 저장합니다.

### 파일 만들기

VS Code에서 `report.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/07_report.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    page = item["page"]
    reference = f"[PDF p.{page}]({pdf_link}#page={page})"
    sentence = f"- **{item['kind']}** · {item['text']} ({reference})"
    evidence = f"  - 원문 근거 · “{item['quote']}”"
    return [sentence, evidence]
```

### 입력한 줄을 위에서부터 읽기

1. 검증된 항목 사전에서 근거의 PDF 쪽 번호를 꺼냅니다.
2. 읽는 사람에게 보일 쪽 이름과 PDF 뷰어에 전달할 #page 값을 하나의 Markdown 링크로 만듭니다.
3. 항목의 종류, 한국어 요약, 방금 만든 링크를 한 줄로 합칩니다.
4. 바로 아래에 들여쓴 원문 인용 줄을 추가합니다.
5. 두 문자열을 순서대로 반환하면 호출한 쪽에서 보고서 줄 목록에 이어 붙일 수 있습니다.

### 저장 후 실행

```bash
python check.py 7
```

**확인할 출력**　보고서 | output/report.md. 마지막에 [7/8] report.py 확인 완료가 표시됩니다.

생성된 Markdown을 미리 보기로 열어 쪽 번호와 원문 인용이 함께 적혔는지 확인합니다.

**막히는 지점**　보고서에서 PDF를 여는 상대경로는 output 폴더를 기준으로 계산합니다. 복사할 때 downloads 폴더도 함께 보관합니다.

### 07 전체 코드  ·  report.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""검증된 요약과 원문 근거를 Markdown 보고서로 저장한다."""

import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote


OUTPUT = Path(__file__).resolve().parent / "output"
SOURCE_NAMES = {"arxiv": "arXiv", "scholar": "Google Scholar (SerpApi)"}


def format_finding(item, pdf_link):
    """근거 한 건을 보고서의 두 줄로 만든다."""
    # 수업 입력 시작
    page = item["page"]
    reference = f"[PDF p.{page}]({pdf_link}#page={page})"
    sentence = f"- **{item['kind']}** · {item['text']} ({reference})"
    evidence = f"  - 원문 근거 · “{item['quote']}”"
    return [sentence, evidence]
    # 수업 입력 끝


def write_complete(path, text):
    with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary_path = Path(file.name)
    try:
        temporary_path.write_text(text, encoding="utf-8")
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


def save_report(keyword, results, cfg, failures=None):
    failures = failures or []
    practice = cfg["mode"] == "practice"
    fixture = practice or cfg["live_source"] == "fixture"
    tag = "practice" if practice else cfg["provider"]
    model = "교육용 응답 재현" if practice else f"{tag} / {cfg['models'][tag]}"
    source = "교육용 가상 논문" if fixture else SOURCE_NAMES[cfg["live_source"]]
    lines = [f"# {keyword} · 논문 요약", "", f"- 수집 출처 · {source}",
             f"- 요약 방식 · {model}", f"- 처리 완료 {len(results)}편 · 실패 {len(failures)}편", ""]
    if not results and not failures:
        lines += ["검색된 문서가 없습니다.", ""]

    for paper, summary in results:
        relative = Path(os.path.relpath(paper["local_pdf"], OUTPUT)).as_posix()
        pdf_link = quote(relative, safe="/.")
        lines += [f"## {paper['title']}", "", f"[내려받은 원문 PDF]({pdf_link})"]
        if not fixture:
            lines.append(f"[{source} 논문 페이지]({paper['url']})")
        lines += ["", f"전체 {summary['pages']}쪽 중 본문을 전달한 페이지 "
                      f"{len(summary['processed_pages'])}쪽 · 처리한 묶음 {summary['chunks']}개", ""]
        findings = summary["findings"]
        for item in findings:
            lines.extend(format_finding(item, pdf_link))
        missing = [kind for kind in ("목적", "방법", "결과") if all(f["kind"] != kind for f in findings)]
        if missing:
            lines.append(f"- 처리한 본문에서 근거 미확인 · {', '.join(missing)}")
        lines.extend(f"> {warning}" for warning in summary["warnings"])
        lines.append("")
    if failures:
        lines += ["## 처리 실패", ""]
        lines.extend(f"- {paper['title']} · {reason}" for paper, reason in failures)

    OUTPUT.mkdir(exist_ok=True)
    text = "\n".join(lines).rstrip() + "\n"
    write_complete(OUTPUT / f"report-{tag}.md", text)
    latest = OUTPUT / "report.md"
    write_complete(latest, text)
    return latest
```

## 08. 한 명령으로 검색부터 요약까지 실행

**여덟 모듈 전체 구현**　|　새 파일　`classroom/main.py`

지금까지 만든 모듈을 문서 한 편에 차례로 적용한 뒤, 논문 전체의 결과를 보고서로 저장합니다.

검색어 하나를 받아 PDF 파일, 페이지별 본문, 검증한 요약, Markdown 보고서를 만듭니다. 두 번째 검색어로 바꾸면 같은 흐름을 재사용합니다.

### 파일 만들기

VS Code에서 `main.py`을 새로 생성합니다. 전체를 구현할 때는 바로 다음의 ‘전체 코드’에서 시작합니다. 템플릿을 사용하려면 `templates/08_main.py.txt` 내용을 새 파일에 복사하고, 표시된 범위의 임시 줄을 아래 코드로 교체합니다.

### 직접 입력할 코드

```python
    path = download_pdf(paper, cfg)
    pages = read_pages(path)
    summary = summarize(pages, cfg)
    paper["local_pdf"] = path
    return paper, summary
```

### 입력한 줄을 위에서부터 읽기

1. 검색으로 찾은 한 편의 원문을 다운로드하고 저장 위치를 받습니다.
2. 방금 저장한 PDF를 열어 페이지 목록으로 바꿉니다.
3. 같은 페이지 목록과 설정으로 논문 한 편의 요약을 얻습니다.
4. 논문 정보에 내려받은 파일의 경로를 기록해 보고서가 원문에 연결될 수 있게 합니다.
5. 논문 정보와 요약을 쌍으로 반환합니다. 바깥 반복문에서 결과를 모은 뒤 save_report가 한 번 저장합니다.

### 저장 후 실행

```bash
python check.py 8
```

**확인할 출력**　처리 완료 2편 · 실패 0편. 마지막에 [8/8] main.py 확인 완료가 표시됩니다.

드론 문서 두 편의 완료 건수와 보고서 경로를 확인합니다. 검색어를 바꿔 예지보전 문서 한 편에서도 동일하게 실행합니다.

**막히는 지점**　run에서는 한 편이 실패해도 나머지 문서를 계속 처리합니다. 성공 수치와 실패 목록을 함께 읽어야 누락된 문서를 알 수 있습니다.

### 08 전체 코드  ·  main.py

같은 이름의 파일에 아래 내용을 위에서부터 입력합니다. 들여쓰기를 유지합니다. 복사하려면 Markdown 교재의 같은 코드 블록을 사용하세요.

```python
"""실행 예: python main.py "drone object tracking" """

import argparse
import sys
from time import perf_counter

from downloader import download_pdf
from reader import read_pages
from report import save_report
from search import search_papers
from settings import load_settings
from summarizer import summarize


def process_paper(paper, cfg):
    """한 편의 링크를 PDF 파일, 페이지 목록, 검증된 요약 순서로 변환한다."""
    # 수업 입력 시작
    path = download_pdf(paper, cfg)
    pages = read_pages(path)
    summary = summarize(pages, cfg)
    paper["local_pdf"] = path
    return paper, summary
    # 수업 입력 끝


def run(keyword):
    started = perf_counter()
    cfg = load_settings()
    papers = search_papers(keyword, cfg)
    print(f"검색 결과 {len(papers)}편 · {perf_counter() - started:.1f}초")

    results = []
    failures = []
    for index, paper in enumerate(papers, 1):
        print(f"[{index}/{len(papers)}] {paper['title']}", flush=True)
        paper_started = perf_counter()
        try:
            collected, summary = process_paper(paper, cfg)
        except (OSError, ValueError, RuntimeError) as error:
            failures.append((paper, str(error)))
            print(f"  처리 실패 · {error}", file=sys.stderr)
            continue
        results.append((collected, summary))
        print(f"  근거 {len(summary['findings'])}건 · {perf_counter() - paper_started:.1f}초")

    path = save_report(keyword, results, cfg, failures)
    print(f"처리 완료 {len(results)}편 · 실패 {len(failures)}편 · 총 {perf_counter() - started:.1f}초")
    print(f"보고서 {path}")
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keyword", help="띄어쓰기가 있는 검색어는 큰따옴표로 감싸세요.")
    try:
        sys.exit(run(parser.parse_args().keyword))
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"실행 중단 · {error}")
```

## 실행 비교  ·  같은 PDF로 세 제공사 바꿔 보기

여덟 파일을 모두 만든 후 아래 명령을 새 검색어로 한 번 더 실행합니다. 준비된 드론 주제는 두 편, 예지보전 주제는 한 편입니다. 각 실행 후 output/report.md를 열고 다음 검색으로 덮어쓰기 전에 필요한 결과를 보관합니다.

```bash
python main.py "drone object tracking"
python main.py "predictive maintenance"
```

### 실제 모델로 같은 두 페이지 비교하기

config.toml의 기존 세 항목을 아래처럼 고칩니다. 한 편을 고정하고 모델을 바꿀 때에는 max_papers를 1로 둡니다. 교육용 응답으로 돌아가려면 mode를 practice로 설정합니다.

```toml
mode = "live"
live_source = "fixture"
provider = "openai"
max_papers = 1
```

| API | provider | 환경변수 |
| --- | --- | --- |
| OpenAI | openai | OPENAI_API_KEY |
| Gemini | gemini | GEMINI_API_KEY |
| Claude | claude | ANTHROPIC_API_KEY |

같은 터미널 세션에 해당 기관에서 발급받은 키를 설정합니다. PowerShell 예시입니다. Gemini와 Claude는 환경변수 이름을 표에 맞게 바꿉니다.

```powershell
$key = Read-Host "API key" -AsSecureString
$env:OPENAI_API_KEY = [System.Net.NetworkCredential]::new('', $key).Password
python main.py "drone object tracking"
```

openai, gemini, claude로 provider를 한 줄씩 바꾸고 매번 같은 검색어로 실행합니다. output/report-openai.md, report-gemini.md, report-claude.md에서 인용한 쪽과 표현을 대조합니다. 키와 모델 권한은 각 서비스 계정에 따라 다릅니다.

**공개 웹에서 수집**　live 모드에서 live_source를 arxiv로 바꾸면 arXiv 검색 → 실제 PDF 다운로드 → 모델 요약으로 연결됩니다. 네트워크와 선택한 제공사의 키가 필요합니다. 실습의 요청량은 max_papers와 max_chunks로 조절합니다.

**Google Scholar에서 수집**　live_source를 scholar로 두면 SerpApi의 google_scholar 검색 → PDF 링크가 있는 결과만 선택 → 원문 다운로드 → 모델 요약으로 연결됩니다. Google Scholar는 프로그램의 직접 접속을 봇으로 보고 차단하므로, 검색 결과를 JSON으로 대신 받아 주는 SerpApi를 씁니다. serpapi.com에서 무료로 가입하고 대시보드의 64자리 API Key를 복사해 같은 터미널에 설정합니다. 이름이 비슷한 다른 검색 API 서비스의 키는 동작하지 않습니다. 요약 단계에 쓸 모델 API 키도 함께 필요합니다.

```powershell
$env:SERPAPI_API_KEY = "복사한_키"
python main.py "drone object tracking"
```

추천 검색어는 "predictive maintenance"와 "drone object tracking"입니다. 내려받은 원문은 downloads/scholar에 저장됩니다. 다운로드를 막는 사이트(ResearchGate, ScienceDirect, MDPI, IEEE Xplore)의 링크는 검색 단계에서 건너뛰고, 그 밖에 다운로드가 막힌 논문(HTTP 403, 로그인 페이지)은 보고서의 처리 실패에 사유와 함께 남고 나머지 논문은 계속 처리됩니다. 인용이 원문과 맞지 않는 요약 항목은 제외되고 터미널에 제외 건수가 표시됩니다. Windows에서 SSL 인증서 확인 실패가 나오면 PowerShell에서 curl.exe -sI https://arxiv.org 를 한 번 실행한 뒤 다시 시도합니다.

## 부록  ·  adapters/openai.py

OpenAI Responses 요청은 instructions에 지시문, input에 원문을 넣습니다. 완료 상태를 확인한 다음 message 안의 output_text 항목을 모읍니다.

세 함수는 동일하게 pages와 cfg를 받고, API의 텍스트 응답을 공통 JSON 객체로 반환합니다. request_parts·post_json·read_json의 전체 구현은 classroom/adapters/common.py에 있습니다.

**어댑터만 먼저 점검**　아래 명령은 해당 업체의 요청·응답 형식을 모의 검증합니다. API 키 없이 실행할 수 있습니다.

```bash
python check_adapter.py openai
```

```python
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
```

## 부록  ·  adapters/gemini.py

Gemini는 모델 ID를 URL에 넣고 systemInstruction과 contents로 지시문과 원문을 나눕니다. candidates 안에서 생성이 종료된 항목의 본문을 가져옵니다.

세 함수는 동일하게 pages와 cfg를 받고, API의 텍스트 응답을 공통 JSON 객체로 반환합니다. request_parts·post_json·read_json의 전체 구현은 classroom/adapters/common.py에 있습니다.

**어댑터만 먼저 점검**　아래 명령은 해당 업체의 요청·응답 형식을 모의 검증합니다. API 키 없이 실행할 수 있습니다.

```bash
python check_adapter.py gemini
```

```python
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
```

## 부록  ·  adapters/claude.py

Claude Messages는 system에 지시문을 넣고 messages 목록에 원문을 넣습니다. 종료 원인을 확인한 다음 content의 text 블록을 읽습니다.

세 함수는 동일하게 pages와 cfg를 받고, API의 텍스트 응답을 공통 JSON 객체로 반환합니다. request_parts·post_json·read_json의 전체 구현은 classroom/adapters/common.py에 있습니다.

**어댑터만 먼저 점검**　아래 명령은 해당 업체의 요청·응답 형식을 모의 검증합니다. API 키 없이 실행할 수 있습니다.

```bash
python check_adapter.py claude
```

```python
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
```

