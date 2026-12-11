import tiktoken
from sentence_transformers import SentenceTransformer, util

# 1) 토큰 수 예상 API 비용 계산기
enc = tiktoken.get_encoding("cl100k_base")


def estimate_cost(text: str, price_per_1m: float = 3.0) -> tuple[int, float]:
    n_tokens = len(enc.encode(text))
    return n_tokens, (n_tokens / 1_000_000) * price_per_1m


tokens, cost = estimate_cost("안녕하세요. 오늘 고객 문의 500건을 분류해야 합니다.", 3.0)
print(f"토큰수: {tokens}개 / 예상 입력 비용: ${cost:.6f}")

# 2) 키워드가 달라도 의미로 찾는 FAQ검색("패스워드 -> 비밀번호")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
faq = [
    "비밀번호를 잊어버렸어요",
    "환불은 어떻게 받나요?",
    "계정 비밀번호를 재설정하는 방법",
]
faq_vecs = model.encode(faq)
q_vec = model.encode("패스워드를 변경하고 싶어")

scores = util.cos_sim(q_vec, faq_vecs)[0]
for score, text in sorted(zip(scores.tolist(), faq), reverse=True)[:2]:
    print(f"유사도 {score:.3f}-> {text}")
