from dotenv import load_dotenv
from google import genai
from google.genai import types
import numpy as np

load_dotenv()
client = genai.Client()

CHAT_MODEL = "gemini-3.8-flash"
EMBED_MODEL = "gemini-embedding-001"


def embed_texts(texts: list[str], normalize: bool = True) -> np.ndarray:
    if not texts:
        return np.empty((0, 0), dtype=np.float32)
    res = client.models.embed_content(
        model=EMBED_MODEL,
        contents=texts,
    )
    vecs = np.array([emb.values for emb in res.embeddings], dtype=np.float32)
    if normalize:
        norms = np.linalg.norm(vecs, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1.0, norms)
        vecs = vecs / norms
    return vecs


def load_chunks(path: str, size: int = 200, overlap: int = 40) -> list[str]:
    """긴 글을 겹치게 조금씩 잘라 리스트로 만든다."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    chunks = []
    step = max(1, size - overlap)
    start = 0
    while start < len(text):
        piece = text[start : start + size]
        if piece.strip():
            chunks.append(piece)
        start += step
    return chunks


chunks = load_chunks("my_doc.txt")
chunk_vectors = embed_texts(chunks, normalize=True)


def search(question: str, top_k: int = 3) -> list[str]:
    if len(chunks) == 0:
        return []
    q = embed_texts([question], normalize=True)[0]
    score = chunk_vectors @ q  # 정규화했으므로 내적 = 코사인 유사도
    best = np.argsort(score)[::-1][:top_k]  # 점수 높은 순서
    return [chunks[int(i)] for i in best]


def ask(question: str) -> str:
    context = "\n\n---\n\n".join(search(question))
    prompt = f"""아래 [자료]만 근거로 질문에 답해.
자료에 답이 없으면 "자료에서 찾을 수 없습니다"라고 말해.

[자료]
{context}

[질문]
{question}"""

    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=1000,
        ),
    )
    return response.text or ""


while True:
    q = input("질문: ")
    if q.strip() in ("quit", "exit"):
        break
    print(ask(q))
