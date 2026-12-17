from dotenv import load_dotenv
from google import genai
from google.genai import types
import numpy as np
from pathlib import Path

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


def load_folder_chunks(folder: str, size: int = 200, overlap: int = 40):
    chunks = []
    sources = []
    step = max(1, size - overlap)
    for file_path in sorted(Path(folder).glob("*")):
        if file_path.suffix.lower() not in {".txt", ".md"}:
            continue
        text = file_path.read_text(encoding="utf-8")
        start = 0
        while start < len(text):
            piece = text[start : start + size]
            if piece.strip():
                chunks.append(piece)
                sources.append(file_path.name)
            start += step
    return chunks, sources


chunks, sources = load_folder_chunks("docs")
chunk_vectors = embed_texts(chunks, normalize=True)


def search(question: str, top_k: int = 3):
    if len(chunks) == 0:
        return []
    q = embed_texts([question], normalize=True)[0]
    scores = chunk_vectors @ q
    best = np.argsort(scores)[::-1][:top_k]
    return [(int(i), float(scores[i]), chunks[int(i)]) for i in best]


def ask(question: str) -> str:
    found = search(question)
    context = "\n\n---\n\n".join(chunk for _, _, chunk in found)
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

    print("\n[근거로 사용한 조각]")
    print(f"- {sources[i]} / 조각 #{i} (유사도 {score:.2f}): {chunk[:40]}...")
    for i, score, chunk in found:
        print(f"- 조각 #{i} (유사도 {score:.2f}): {chunk[:40]}...")
    return response.text or ""


while True:
    q = input("질문: ")
    if q.strip() in ("quit", "exit"):
        break
    print(ask(q))


# 테스트해 볼 질문 및 eval_set 예시
# "얼마 이상 사면 무료 배송인가요?" (기대 키워드: "50,000원")

# "단순 변심 반품 배송비는 얼마예요?" (기대 키워드: "6,000원")

# "적립금은 얼마부터 쓸 수 있나요?" (기대 키워드: "3,000원")

# "오프라인 매장 위치가 어디인가요?" (문서에 없는 내용이라 "자료에서 찾을 수 없습니다" 답변 확인용)


eval_set = [
    {"question": "연차는 며칠인가요?", "keyword": "15일"},
    {"question": "점심시간은 언제인가요?", "keyword": "12시"},
    {"question": "재택근무 신청은 어떻게 하나요?", "keyword": "사전 승인"},
]  # 자기 문서에 맞게 질문과 키워드를 바꾸세요


def retrieval_hit_rate(top_k: int) -> float:
    if not eval_set:
        return 0.0
    hits = 0
    for item in eval_set:
        found = search(item["question"], top_k)
        if any(item["keyword"] in chunk for _, _, chunk in found):
            hits += 1
    return hits / len(eval_set)


for k in (1, 3, 5):
    print(f"top_k={k}: 검색 적중률 {retrieval_hit_rate(k):.0%}")
