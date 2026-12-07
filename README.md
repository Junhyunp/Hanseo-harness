# 한서대학교 · 논문 자동 수집과 AI 요약 실습

**2026년 12월 8일 · 비전공자 대상 · 이론 40분 + 실습 30분**

오늘의 질문은 “드론 영상에서 물체를 놓친 뒤 얼마나 자주 다시 찾았을까?”입니다. 먼저 교육용 논문 2쪽에서 답을 직접 찾아보고, 같은 일을 하는 프로그램을 만듭니다. 마지막에는 검색어 하나로 여러 PDF를 수집하고, 한국어 요약에서 원문 페이지로 돌아가 결과를 확인합니다.

## 저장소 구성

| 항목 | 용도 |
|---|---|
| [docs/](docs/) | [수업용 슬라이드 38장](docs/Hanseo_Beginner_Class.pdf) · [수강생 워크북 30쪽](docs/Hanseo_Beginner_Workbook.pdf) · [복사할 수 있는 코드 교재](docs/Hanseo_Beginner_Workbook.md) |
| [solution/](solution/) | 수업 첫 시연에 쓰는 완성 프로그램. 예제 PDF 검색부터 보고서 저장까지 한 번에 실행 |
| [guided/](guided/) | 30분 현장 실습. 검색, PDF 읽기, 요약 제공사 선택 세 파일을 함께 작성 |
| [classroom/](classroom/) | 여덟 모듈 전체 구현용 시작 폴더. 공통 코드, 모의 검색 서버, PDF 3편, 오프라인 설치 파일 포함 |
| [lessons/](lessons/) · [templates/](templates/) | 01~08단계별 전체 코드와 줄별 설명, 같은 단계의 시작 템플릿 |

> 이 저장소 주소는 `https://github.com/Junhyunp/Hanseo-harness.git` 입니다. 교재 PDF 안의 예제 주소가 다르더라도 이 저장소 주소를 사용하세요.

**실습 데이터**는 드론 추적 2편과 베어링 예지보전 1편의 교육용 가상 논문입니다. 첫 PDF는 [tracking-motion.pdf](solution/fixtures/tracking-motion.pdf)입니다.

## 이론 40분 · 사람이 하는 일부터 따라가기

| 시간 | 강사의 질문과 활동 | 이때 배우는 개념 |
|---|---|---|
| 0~8분 | 논문 2쪽에서 ‘끊긴 추적 24건 중 18건 복구’를 찾아 적습니다. 이를 ‘탐지 정확도 75%’로 바꾸면 무엇이 달라지는지 토론합니다. | 원문, 요약, 근거, 지표의 의미 |
| 8~18분 | 사람이 검색어를 입력하고 결과 링크를 누르고 PDF를 여는 과정을 세 동작으로 나눕니다. 검색 결과를 받은 시점에 실제 PDF도 저장됐는지 확인합니다. | 검색어, URL, 요청과 응답, 크롤링 |
| 18~30분 | 같은 문단에 ‘한 줄로 요약’과 ‘수치·단위·근거 쪽을 함께 기록’이라는 두 지시를 적용해 비교합니다. | 언어 모델, 토큰, 문맥, 프롬프트, API |
| 30~40분 | 요약의 인용은 맞지만 숫자가 틀린 사례를 검토합니다. 프로그램이 검사할 일과 사람이 확인할 일을 정합니다. | 하네스 엔지니어링, 출력 검증, 부분 요약 |

GitHub에서 **clone**하면 수업 코드와 예제 파일이 내 PC에 복사됩니다. 그다음 우리가 만든 프로그램이 **크롤링**을 실행하면 검색어에 해당하는 문서 목록과 원문 PDF를 가져옵니다. 두 동작은 수업 중 서로 다른 시점에 일어납니다.

## 1. 수업 자료를 내 노트북에 복제합니다

이 저장소는 **공개 저장소**입니다. GitHub 계정이나 초대 없이 바로 복제할 수 있습니다. 노트북에는 Git, Python 3.11 이상, VS Code를 준비합니다.

Windows에서는 **PowerShell**, Mac에서는 **터미널**을 엽니다. 파일을 보관할 폴더에서 아래 세 줄을 한 줄씩 실행합니다. 첫 줄이 새 폴더를 만들고 수업 파일을 가져옵니다. 두 번째 줄은 그 폴더로 이동하고, 세 번째 줄은 VS Code에서 이 폴더를 엽니다.

```bash
git clone https://github.com/Junhyunp/Hanseo-harness.git
cd Hanseo-harness
code .
```

주소는 이 GitHub 페이지의 초록색 **Code → HTTPS → 복사**로도 얻을 수 있습니다. `code` 명령이 없으면 **VS Code → 파일 → 폴더 열기 → Hanseo-harness** 순서로 엽니다. 탐색기에 `guided`, `solution`, `classroom`이 보이면 올바른 위치입니다.

## 2. 프로그램이 사용할 Python 준비

VS Code의 **터미널 → 새 터미널**을 열고 저장소 최상위 폴더에서 실행합니다. 설치 파일은 저장소의 `classroom/wheels` 안에 있습니다.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links classroom/wheels -r classroom/requirements.txt
.\.venv\Scripts\python.exe solution/main.py "drone object tracking"
```

`py` 명령을 찾을 수 없다는 오류가 나오면 첫 줄 대신 `python -m venv .venv`를 실행합니다. 나머지 두 줄은 그대로 사용합니다.

**Linux / macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --no-index --find-links classroom/wheels -r classroom/requirements.txt
.venv/bin/python solution/main.py "drone object tracking"
```

VS Code 왼쪽의 `solution/output/report.md`를 열어 미리보기를 선택합니다. 첫 논문의 ‘결과’ 옆 링크가 가리키는 PDF 2쪽에서 “18 of 24 interrupted tracks”를 찾습니다. 기본값은 교육용 논문 2편으로 HTTP 검색·다운로드를 실행하고, 준비한 한국어 요약 응답을 재현합니다. 이 모드에는 API 키가 필요하지 않습니다.

## 3. 강사와 함께 세 모듈을 만듭니다

30분 수업은 복제·열기 5분, 완성본 실행 4분, 세 모듈 작성 14분, 보고서 확인 7분입니다. 새 가상환경과 로컬 패키지를 만들 시간이 추가로 필요할 수 있으므로 강사는 같은 사양의 노트북으로 사전 점검합니다. 수강생은 수업 중 `guided`의 세 파일에서 표시된 `pass` 한 줄씩을 교체합니다. 각 파일은 앞·뒤 단계가 작동하도록 필요한 기본 코드를 갖추고 있습니다.

다음 표의 명령은 **Windows의 저장소 최상위 터미널** 기준입니다. Linux/macOS에서는 `.\.venv\Scripts\python.exe`를 `.venv/bin/python`으로 바꿉니다.

| 순서 | 작성할 파일과 교재 | 실행 명령 | 성공했을 때 볼 것 |
|---|---|---|---|
| 1 | [검색 요청과 PDF 주소 읽기](lessons/02_search.md) → guided/search.py | `.\.venv\Scripts\python.exe guided/check.py 2` | 교육용 논문 두 편의 제목과 주소 |
| 2 | [PDF를 페이지별로 읽기](lessons/04_reader.md) → guided/reader.py | `.\.venv\Scripts\python.exe guided/check.py 4` | PDF 1쪽과 2쪽의 문장 |
| 3 | [요약 제공사 선택](lessons/05_provider.md) → guided/provider.py | `.\.venv\Scripts\python.exe guided/check.py 5` | 목적·방법·결과의 한국어 문장과 근거 |
| 마무리 | guided/main.py 실행 | `.\.venv\Scripts\python.exe guided/main.py "drone object tracking"` | `guided/output/report.md`의 논문 두 편 |

단계별 자료에서 `classroom`에 새 파일을 만들라는 설명은 전체 구현 경로용입니다. 현장 수업에서는 같은 이름의 `guided` 파일을 열고 **직접 입력할 코드** 블록을 따라갑니다. 요약의 근거를 확인한 뒤 검색어를 `"predictive maintenance"`로 바꾸면 베어링 예지보전 문서 한 편으로 결과가 달라집니다.

## 4. 전체 여덟 모듈을 처음부터 작성합니다

`classroom`에는 연습 서버와 공통 보조 코드가 들어 있습니다. [수강생용 교재](docs/Hanseo_Beginner_Workbook.md)의 전체 구현 과정에 따라 `config.toml`과 여덟 파일을 순서대로 직접 만듭니다. `templates/`에는 시작 코드, `solution/`에는 같은 기능의 전체 코드가 있습니다.

| 순서 | 구현 파일 | 동작 |
|---|---|---|
| 1 | settings.py | 수집 경로·요약 모드·모델 ID 읽기 |
| 2 | search.py | 검색어 전송 → 논문 ID와 원문 주소 발견 |
| 3 | downloader.py | 주소 방문 → PDF 파일 저장 |
| 4 | reader.py | 본문 읽기 → (페이지, 텍스트) 목록 |
| 5 | provider.py | 설정에 맞춰 제공사 호출 → 근거 항목 |
| 6 | summarizer.py | 긴 본문 나누기 → 논문별 결과 합치기 |
| 7 | report.py | 원문 인용과 페이지 링크를 Markdown에 저장 |
| 8 | main.py | 앞 단계들을 검색어 하나로 연결 |

## 5. 실제 논문과 실제 모델 사용

강사가 실행 중인 폴더의 `config.toml`을 엽니다. `mode = "live"`, `live_source = "fixture"`, `max_papers = 1`로 두면 고정된 교육용 PDF 한 편으로 모델을 비교할 수 있습니다. 실제 웹에서 새 논문을 찾으려면 `live_source = "scholar"`(Google Scholar) 또는 `live_source = "arxiv"`(arXiv)를 사용합니다.

| provider | 실행 환경변수 | 전체 코드 |
|---|---|---|
| openai | OPENAI_API_KEY | [OpenAI 호출](solution/adapters/openai.py) |
| gemini | GEMINI_API_KEY | [Gemini 호출](solution/adapters/gemini.py) |
| claude | ANTHROPIC_API_KEY | [Claude 호출](solution/adapters/claude.py) |

계정의 API 키를 실행할 터미널의 환경변수에 설정합니다. 실제 호출에는 인터넷과 모델 접근 권한이 필요하며 사용량이 발생할 수 있습니다. 업체를 바꾸려면 `provider`를 변경하고 같은 검색어로 다시 실행합니다. `output/report-openai.md`, `report-gemini.md`, `report-claude.md`에 각 결과가 남습니다.

### Google Scholar에서 논문 찾기 (SerpApi)

Google Scholar는 프로그램이 직접 접속하면 봇 차단(CAPTCHA)이 걸립니다. 그래서 검색 결과를 JSON으로 대신 받아 주는 **SerpApi**를 사용합니다. 무료 계정의 월간 검색 횟수 안에서 실습할 수 있습니다.

1. [serpapi.com](https://serpapi.com)에서 무료로 가입하고 이메일 인증을 마칩니다.
2. 대시보드의 **Your Private API Key**를 복사합니다. 키는 **64자리 영문·숫자**입니다. 이름이 비슷한 다른 검색 API 서비스(예: SearchApi)의 키는 동작하지 않으니 주소가 `serpapi.com`인지 확인합니다.
3. 실행할 터미널에 키를 설정합니다. 이 설정은 그 터미널 창에만 유지됩니다.
4. `config.toml`에서 `mode = "live"`, `live_source = "scholar"`, 사용할 `provider`를 확인합니다. 요약 단계는 실제 모델을 호출하므로 위 표의 모델 API 키도 함께 설정합니다.

**Windows PowerShell**

```powershell
$env:SERPAPI_API_KEY = "복사한_키"
$env:OPENAI_API_KEY = "모델_API_키"
.\.venv\Scripts\python.exe solution/main.py "drone object tracking"
```

**Linux / macOS**

```bash
export SERPAPI_API_KEY="복사한_키"
export OPENAI_API_KEY="모델_API_키"
.venv/bin/python solution/main.py "drone object tracking"
```

**추천 검색어**: `"predictive maintenance"` (상위 논문 2편 모두 내려받기 가능), `"drone object tracking"`.

검색 결과 중 **바로 내려받을 수 있는 PDF 링크가 있는 논문만** 수집하며, 원문은 `downloads/scholar/`에 저장됩니다. 프로그램의 다운로드를 막는 사이트(ResearchGate, ScienceDirect, MDPI, IEEE Xplore)의 PDF 링크는 검색 단계에서 건너뜁니다. 그 밖의 사이트가 다운로드를 막으면(HTTP 403 또는 로그인 페이지) 그 논문은 보고서의 **처리 실패**에 사유와 함께 기록되고 나머지 논문은 계속 처리됩니다.

실제 논문 PDF에서 모델이 고른 인용 중 원문과 맞지 않는 항목은 **그 항목만 제외**되고, 터미널에 `근거 확인 실패로 제외 N건`이 표시됩니다. 보고서에 남은 요약도 숫자와 단위가 원문과 같은지 PDF 쪽 링크를 열어 직접 확인합니다.

Windows에서 `SSL 인증서 확인 실패`가 나오면 PowerShell에서 아래 명령을 한 번 실행한 뒤 다시 시도합니다. Windows가 필요한 루트 인증서를 내려받습니다.

```powershell
curl.exe -sI https://arxiv.org
```
 같은 검색어는 하루 동안 저장된 검색 결과를 다시 사용하므로 무료 검색 횟수가 줄지 않습니다. API 키는 화면 공유나 파일에 남기지 않습니다.
