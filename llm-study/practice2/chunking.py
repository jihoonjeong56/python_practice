def split_into_chunks(text: str, chunk_size: int = 80, overlap: int = 20) -> list[str]:
    """문맥이 끊기지 않도록 앞뒤를 overlap만큼 겹쳐서텍스트를 분할합니다. """
    if chunk_size <= overlap:
        raise ValueError("chunk_size는 overlap보다 커야합니다.")

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap 
    return chunks

sample_article = (
    "거대언어모델(LLM)은 방대한 텍스트를 학습해 다음 토큰을 예측합니다. "
    "하지만 학습 시점 이후의 최신 정보나 사내 비공개 문서는 알지 못합니다. "
    "이를 해결하기 위해 외부 문서에서 관련 조각을 검색해 프롬프트에 넣어주는 RAG 기법을 사용합니다."
)

result_chunks = split_into_chunks(sample_article, chunk_size=70, overlap=15)
for idx, chunk in enumerate(result_chunks, start=1):
    print(f"[청크 {idx}] {chunk}")