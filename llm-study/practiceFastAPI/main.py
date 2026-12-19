# pip install fastapi uvicorn

from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai
from google.genai import types
import numpy as np
from pydantic import BaseModel

# 1. 환경 변수 및 Gemini 클라이언트 초기화
load_dotenv()
client = genai.Client()
CHAT_MODEL = "gemini-3.8-flash"
EMBED_MODEL = "gemini-embedding-001"

app = FastAPI(title="My First RAG API", version="1.0.0")

# 2. DTO 정의 (Spring boot 의 request, response 역할)
class AskRequest(BaseModel):
    question: str
    top_k: int = 3

class SourceChunk(BaseModel):
    index: int
    score: float
    content: str

class AskResonse(BaseModel):
    question: str
    answer: str
    sources: list[SourceChunk]

# 3. 기존 RAG 헬퍼 함수
def embed_texts(texts: list[str], normalize: bool = True) -> np.ndarray:
    if not texts:
        return np.empty((0,0), dtype=np.float32)
    res = client.models.embed_content(model=EMBED_MODEL, contents=texts)
    vecs = np.array([emb.values for emb in res.embeddings], dtype=np.float32)
    if normalize:
        norms = np.linalg.norm(vecs, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1.0, norms)
        vecs = vecs / norms
    return vecs

def load_chunks(path: Path, size: int = 200, overlap: int=40) -> list[str]:
    text = path.read_text(encoding="utf-8")
    chunks = []
    step = max(1, size - overlap)
    start = 0
    while start < len(text):
        piece = text[start : start + size]
        if piece.strip():
            chunks.append(piece)
        start += step
    return chunks

# 4. 서버 시작 시 1회 문서 로드 및 임베딩
DOC_PATH = Path(__file__).resolve().parent.parent / "practiceRAG" / "my_doc.txt"
chunks: list[str] = []
chunk_vectors = np.empty((0,0), dtype=np.float32)

@app.on_event("startup")
def startup_event():
    global chunks, chunk_vectors
    if not DOC_PATH.exists():
        raise RuntimeError(f"문서 파일을 찾을 수 없습니다.: {DOC_PATH}")
    chunks = load_chunks(DOC_PATH)
    chunk_vectors = embed_texts(chunks, normalize=True)
    print(f"[INFO] 문서 로드 완료: 청크 {len(chunks)}개")

# 5. 엔드포인트 정의
@app.get("/health")
def health_check():
    return {"status": "ok", "chunks_loaded": len(chunks)}

@app.post("/ask", response_model=AskResonse)
def ask_rag(req: AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="질문을 입력해 주세요.")

    q_vec = embed_texts([req.question], normalize=True)[0]
    scores = chunk_vectors @q_vec
    best_indices = np.argsort(scores)[::-1][: req.top_k]

    found = [
        SourceChunk(
            index=int(i), score=round(float(scores[i]), 4), content=chunks[int(i)]
        )
        for i in best_indices
    ]

    context = "\n\n---\n\n".join(s.content for s in found)
    prompt = f"""아래 [자료]만 근거로 질문에 답해.
    자료에 답이 없으면 "자료를 찾을 수  없습니다." 라고 말해.
    
    [자료]
    {context}

    [질문]
    {req.question}"""

    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=1000,
        )
    )
    return AskResonse(
        question=req.question,
        answer=response.text or "",
        sources=found
    )