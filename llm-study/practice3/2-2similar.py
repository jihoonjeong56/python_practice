import numpy as np

def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """두 벡터의 방향 유사도 계산 (-1 ~ 1, 1에 가까울수록 의미가 비슷함)"""
    return float(np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * (np.linalg.norm(vec_b))))


# [동물, 탈것, 음식] 3가지 특성을 숫자로 표현했다고 가정
docs = {
    "고양이가 소파에서 잔다": np.array([0.92, 0.02, 0.06]),
    "고속도로에서 자동차가 달린다": np.array([0.03, 0.95, 0.02]),
    "아침에 신선한 사과를 먹는다": np.array([0.05, 0.05, 0.90]),
    "강아지가 공원에서 뛰어논다": np.array([0.88, 0.08, 0.04]),
}

query = np.array([0.90, 0.05, 0.05])  # "반려동물"에 가까운 질문 벡터

scores = {title: cosine_similarity(query, vec) for title, vec in docs.items()}
for title, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
    print(f"유사도 {score:.3f} | {title}")