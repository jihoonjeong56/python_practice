from collections import Counter

with open("memo.txt", "r", encoding="utf-8") as f:
    text = f.read()

counts = Counter(text.split())
for word, n in counts.most_common(5):
    print(word, n)