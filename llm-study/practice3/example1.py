import numpy as np


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


docs = {
    "고양이가 잔다": np.array([0.9, 0.0, 0.1]),
    "자동차가 달린다": np.array([0.0, 0.9, 0.1]),
    "사과를 먹는다": np.array([0.1, 0.0, 0.9]),
    "강아지가 뛴다": np.array([0.8, 0.1, 0.0]),
}

query = np.array([0.85, 0.05, 0.05])

scores = {text: cosine_similarity(query, vec) for text, vec in docs.items()}

for text, score in scores.items():
    print(f"{score:.3f} {text}")

best = max(scores, key=scores.get)
print("가장 비슷한 문서:", best)
