# LLM 엔지니어 입문 실습 기록 (Google AI Studio 버전)

파이썬 기초부터 시작해 **Google AI Studio (Gemini API)** 기반의 챗봇과 **RAG(검색 증강 생성)** 문서 검색 챗봇을 직접 구현한 학습 및 실습 프로젝트.
Date : 20261209 ~ 20261218

---

## 개발 환경 및 기술 스택

### 가상환경

- **언어:** Python 3.x (외장하드 임베디드 환경 및 `.venv` 가상환경)
- **AI / LLM:** Google AI Studio (`google-genai` 공식 SDK)
  - **답변 생성 모델:** `gemini-3.8-flash`
  - **임베딩 모델:** `gemini-embedding-001`
- **사용 라이브러리:** `google-genai`, `python-dotenv`, `numpy`, `pandas`, `requests`,`tiktoken`, `sentence-transformers`

---

## 진행 단계 및 구현 내용

### 0~4단계. 기초 및 핵심 원리 학습

- **0단계 (환경 준비):** 가상환경(`.venv`) 구축, 패키지 설치, VS Code 인터프리터 연동

```
cmd를 원하는 경로로 지정
mkdir llm-study
cd llm-study
python -m venv .venv

가상환경 실행(window cmd)
.venv\Scripts\Activate.bat
```

- **1~2단계 (파이썬 기초·실무):** 자료구조, 함수, 파일 입출력, `JSON`, `try/except` 예외 처리, `requests`, `.env` API 키 관리
- **3단계 (데이터·수학 감각):** `NumPy` 배열/행렬 곱, 코사인 유사도 직접 구현, `pandas` 평가 결과 요약
- **4단계 (LLM 이해):** 토큰화, 임베딩, `temperature`, 프롬프트 작성 4요소

### 5단계. LLM API 챗봇 만들기 (`practice5/`)

Anthropic 기준 원문 예제를 **무료 티어로 이용 가능한 Google AI Studio(`google-genai`)** 버전으로 전환해 구현했습니다.

- **단발성 호출 & 시스템 프롬프트:** `client.models.generate_content()` 및 `system_instruction` 적용
- **대화 이력 유지 챗봇:** `history` 누적 방식 구현 및 `/reset`, `/usage`(토큰 누적) 명령어 추가
- **스트리밍 출력:** `generate_content_stream()`으로 실시간 응답 출력
- **구조화된 출력 (JSON):** `response_mime_type="application/json"` 활용 리뷰 분석 및 `batch_reviews.py` CSV 저장
- **도구 호출 (Tool Use / Function Calling):** 날씨 조회(`get_weather`), 덧셈(`add`) 함수를 `client.chats.create()` + `send_message()` 권장 패턴으로 연동

### 6단계. RAG 문서 검색 챗봇 만들기 (`practiceRAG/`)

외부 벡터 DB 없이 **NumPy + Gemini Embedding API**만으로 RAG 전체 파이프라인을 직접 구현했습니다.

- **청크 분할 & 임베딩:** 문서를 `size=200`, `overlap=40`으로 분할 후 `gemini-embedding-001`로 벡터화 및 정규화
- **코사인 유사도 검색:** 정규화된 벡터의 내적(`chunk_vectors @ q`)으로 상위 `top_k`개 관련 조각 검색
- **근거 기반 답변 생성:** `[자료]만 근거로 답해` 프롬프트로 환각(hallucination) 방지
- **실전 확장 기능:**
  - 답변과 함께 근거 조각 번호 및 유사도 점수 출력
  - `docs/` 폴더 내 여러 문서(`.txt`, `.md`) 통합 로드 및 파일명 출처 표기 (`my_doc.txt`, `faq_doc.txt`)
  - `eval_set`과 `retrieval_hit_rate(top_k)`를 이용한 검색 적중률 정량 평가

---

## 실행 방법

### 1. 패키지 설치

```
pip install google-genai python-dotenv numpy pandas requests
```

### 2. API 키 설정

프로젝트 루트에 `.env` 파일을 생성하고 Google AI Studio에서 발급받은 무료 키를 입력합니다. (`.env`는 `.gitignore`에 반드시 추가)

```env
GEMINI_API_KEY=여기에_발급받은_API_키_입력
```

---

## 주요 트러블슈팅 기록

| 발생 이슈                                           | 원인                                          | 해결 방법                                                                                                    |
| :-------------------------------------------------- | :-------------------------------------------- | :----------------------------------------------------------------------------------------------------------- |
| `Import "dotenv" could not be resolved`             | VS Code 인터프리터 불일치 또는 패키지 미설치  | 외장하드 파이썬 경로에 `python-dotenv` 설치 후 인터프리터 재지정                                             |
| `503 UNAVAILABLE` (서버 일시 혼잡)                  | Google Gemini 무료 티어 순간 트래픽 급증      | `try...except APIError/ServerError` 예외 처리, 자동 재시도 래퍼 함수 및 호출 간 대기 시간(`time.sleep`) 적용 |
| `AFC in Models.generate_content is not recommended` | 단발성 호출에서 자동 함수 호출(AFC) 사용 경고 | SDK 권장 패턴인 `client.chats.create()` + `chat.send_message()` 구조로 변경                                  |
| `FileNotFoundError: 'my_doc.txt'`                   | 터미널 실행 위치(CWD)와 파일 위치 불일치      | `Path(__file__).resolve().parent` 기준 절대경로로 파일 로드                                                  |

---

## 7단계 :FastAPI RAG API 서버 구축 (`practiceFastAPI`)

6단계에서 구현한 Google AI Studio 기반 RAG 파이프라인(청크 분할 → 임베딩 → 코사인 유사도 검색 → 답변 생성)을 **FastAPI** 백엔드 서버로 감싸 HTTP API 형태로 제공.

### 폴더 구조 추가

```text
llm-study/
├── .env
├── practiceRAG/
│   ├── my_doc.txt
│   ├── faq_doc.txt
│   └── noLibraryVer.py
└── practiceFastAPI/
    └── main.py          # FastAPI 서버 및 RAG 엔드포인트
```

### 패키지 설치 및 서버 실행

```
# 패키지 설치
pip install fastapi uvicorn

#개발 서버 실행 (--reload: 코드 변경 시 자동 재시작)
uvicorn practiceFastAPI.main:app --reload
# (경로 이슈 발생 시: python -m uvicorn practiceFastAPI.main:app --reload)
```

- 서버 기동 시 @app.on_event("startup")에서 my_doc.txt를 로드하고 임베딩을 1회 계산
- Swagger UI (자동 API 문서): http://127.0.0.1:8000/docs

### 제공 엔드포인트

| Method | Endpoint  | 설명                                                                            |
| :----- | :-------- | :------------------------------------------------------------------------------ |
| `GET`  | `/health` | 서버 상태 및 로드된 청크 수(`chunks_loaded`) 확인                               |
| `POST` | `/ask`    | 질문(`question`, `top_k`)을 받아 RAG 답변(`answer`)과 근거 청크(`sources`) 반환 |

## 향후 개선 및 확장 계획 (Next Steps)

현재 프로토타입 수준의 RAG 파이프라인을 실무 프로덕션 환경에 적합하도록 고도화하기 위한 단계별 계획입니다.

### 1. 서버 생명주기 및 안정성 강화 (Stability & Architecture)

- **`lifespan` 이벤트 핸들러 전환:** Deprecated 예정인 `@app.on_event("startup")`을 최신 FastAPI 표준인 `lifespan` 컨텍스트 매니저로 마이그레이션하여 리소스(클라이언트, 벡터 인덱스 등) 초기화 및 종료 생명주기를 안전하게 관리합니다.
- **Gemini API 예외 처리 및 재시도 로직:** 일시적인 서버 과부하(`503 UNAVAILABLE`) 및 할당량 초과(`429 RESOURCE_EXHAUSTED`) 오류에 대응하기 위해 지수 백오프(Exponential Backoff) 기반의 자동 재시도 로직(`tenacity` 등)을 적용합니다.

### 2. 검색 정확도 및 데이터 확장 (Retrieval & Data Pipeline)

- **다중 문서 로드 및 출처(`source`) 표기:** 단일 `my_doc.txt` 의존성을 제거하고 `docs/` 디렉토리 내 다수의 문서를 일괄 로드하도록 확장합니다. 검색된 청크의 메타데이터에 원본 파일명을 저장하여 최종 API 응답에 출처(`sources`)를 함께 반환합니다.
- **유사도 임계값(Threshold) 필터링:** 벡터 검색 시 코사인 유사도 점수를 검증하여 설정된 기준치 미만의 무관한 청크를 프롬프트 컨텍스트에서 제외합니다. 이를 통해 LLM의 환각(Hallucination)을 방지하고, 관련 문서가 없을 경우 예외 안내를 반환합니다.

### 3. 생성 품질 및 사용자 경험 개선 (Generation & UX)

- **출력 토큰(`max_output_tokens`) 상향 조정:** 긴 답변 생성 시 텍스트가 중간에 잘리는 현상을 방지하기 위해 생성 설정의 최대 토큰 한도를 상향하고, 응답의 `finish_reason`을 모니터링합니다.
- **스트리밍 응답(`POST /ask/stream`) 구현:** 전체 답변 생성 완료까지 대기하는 지연 시간(Latency)을 줄이기 위해, FastAPI의 `StreamingResponse`와 비동기 제너레이터를 활용한 실시간 토큰 스트리밍 엔드포인트를 추가합니다.
