# LLM 엔지니어 입문 실습 기록 (Google AI Studio 버전)

파이썬 기초부터 시작해 **Google AI Studio (Gemini API)** 기반의 챗봇과 **RAG(검색 증강 생성)** 문서 검색 챗봇을 직접 구현한 학습 및 실습 프로젝트.
Date : 20261209 ~ 20261218
---
## 개발 환경 및 기술 스택

### 가상환경

* **언어:** Python 3.x (외장하드 임베디드 환경 및 `.venv` 가상환경)
* **AI / LLM:** Google AI Studio (`google-genai` 공식 SDK)
  * **답변 생성 모델:** `gemini-3.8-flash`
  * **임베딩 모델:** `gemini-embedding-001`
* **사용 라이브러리:** `google-genai`, `python-dotenv`, `numpy`, `pandas`, `requests`,`tiktoken`, `sentence-transformers`

---

## 진행 단계 및 구현 내용

### 0~4단계. 기초 및 핵심 원리 학습
* **0단계 (환경 준비):** 가상환경(`.venv`) 구축, 패키지 설치, VS Code 인터프리터 연동
```
cmd를 원하는 경로로 지정
mkdir llm-study
cd llm-study
python -m venv .venv

가상환경 실행(window cmd)
.venv\Scripts\Activate.bat
```
* **1~2단계 (파이썬 기초·실무):** 자료구조, 함수, 파일 입출력, `JSON`, `try/except` 예외 처리, `requests`, `.env` API 키 관리
* **3단계 (데이터·수학 감각):** `NumPy` 배열/행렬 곱, 코사인 유사도 직접 구현, `pandas` 평가 결과 요약
* **4단계 (LLM 이해):** 토큰화, 임베딩, `temperature`, 프롬프트 작성 4요소

### 5단계. LLM API 챗봇 만들기 (`practice5/`)
Anthropic 기준 원문 예제를 **무료 티어로 이용 가능한 Google AI Studio(`google-genai`)** 버전으로 전환해 구현했습니다.
* **단발성 호출 & 시스템 프롬프트:** `client.models.generate_content()` 및 `system_instruction` 적용
* **대화 이력 유지 챗봇:** `history` 누적 방식 구현 및 `/reset`, `/usage`(토큰 누적) 명령어 추가
* **스트리밍 출력:** `generate_content_stream()`으로 실시간 응답 출력
* **구조화된 출력 (JSON):** `response_mime_type="application/json"` 활용 리뷰 분석 및 `batch_reviews.py` CSV 저장
* **도구 호출 (Tool Use / Function Calling):** 날씨 조회(`get_weather`), 덧셈(`add`) 함수를 `client.chats.create()` + `send_message()` 권장 패턴으로 연동

### 6단계. RAG 문서 검색 챗봇 만들기 (`practiceRAG/`)
외부 벡터 DB 없이 **NumPy + Gemini Embedding API**만으로 RAG 전체 파이프라인을 직접 구현했습니다.
* **청크 분할 & 임베딩:** 문서를 `size=200`, `overlap=40`으로 분할 후 `gemini-embedding-001`로 벡터화 및 정규화
* **코사인 유사도 검색:** 정규화된 벡터의 내적(`chunk_vectors @ q`)으로 상위 `top_k`개 관련 조각 검색
* **근거 기반 답변 생성:** `[자료]만 근거로 답해` 프롬프트로 환각(hallucination) 방지
* **실전 확장 기능:**
  * 답변과 함께 근거 조각 번호 및 유사도 점수 출력
  * `docs/` 폴더 내 여러 문서(`.txt`, `.md`) 통합 로드 및 파일명 출처 표기 (`my_doc.txt`, `faq_doc.txt`)
  * `eval_set`과 `retrieval_hit_rate(top_k)`를 이용한 검색 적중률 정량 평가

---

##  실행 방법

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

##  주요 트러블슈팅 기록

| 발생 이슈 | 원인 | 해결 방법 |
| :--- | :--- | :--- |
| `Import "dotenv" could not be resolved` | VS Code 인터프리터 불일치 또는 패키지 미설치 | 외장하드 파이썬 경로에 `python-dotenv` 설치 후 인터프리터 재지정 |
| `503 UNAVAILABLE` (서버 일시 혼잡) | Google Gemini 무료 티어 순간 트래픽 급증 | `try...except APIError/ServerError` 예외 처리, 자동 재시도 래퍼 함수 및 호출 간 대기 시간(`time.sleep`) 적용 |
| `AFC in Models.generate_content is not recommended` | 단발성 호출에서 자동 함수 호출(AFC) 사용 경고 | SDK 권장 패턴인 `client.chats.create()` + `chat.send_message()` 구조로 변경 |
| `FileNotFoundError: 'my_doc.txt'` | 터미널 실행 위치(CWD)와 파일 위치 불일치 | `Path(__file__).resolve().parent` 기준 절대경로로 파일 로드 |

---

##  다음 계획 (7단계)
* `.gitignore` 및 `.env.example` 정비 후 GitHub 저장소 공개
* 관심 분야(FastAPI 웹 연동, 에이전트 확장 등)로 심화 학습 진행


