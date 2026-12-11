# \cos(\theta) = \frac{a \cdot b}{\|a\| \, \|b\|}

# 3-2 벡터와 유사도 : LLM의 핵심
# 텍스트를 숫자 벡터로 바꾸면, 두 ㅂㄱ터가 얼마나 같은 방향이간로 의미가 비슷한지 가늠할 수 있음. 이것이 코사인 유사도, 6단계 RAG 기반
# 쉽게 말해 " 두활살표가 같은 방향이면 1, 직각이면 0, 반대변 -1"

import numpy as np


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


cat = np.array([0.9, 0.1, 0.0])
kitten = np.array([0.8, 0.2, 0.1])
car = np.array([0.0, 0.1, 0.9])

print(cosine_similarity(cat, kitten))
print(cosine_similarity(cat, car))
