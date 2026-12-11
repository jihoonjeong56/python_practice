from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
sentences = [
    "강아지가 공원에서 뛰어논다",
    "개가 야외에서 달리고 있다",
    "주식 시장이 하락했다.",
]

vectors = model.encode(sentences)

print(util.cos_sim(vectors[0], vectors[1]))
print(util.cos_sim(vectors[0], vectors[2]))
