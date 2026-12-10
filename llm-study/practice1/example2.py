# sample 2: 단어 빈도 세기
# 문장ㅇ서 단어가 몇번 나왔는지 딕셔너리로 count
text = "the cat and the dog and the bird"
counts = {}

for word in text.lower().split():
    if word in counts:
        counts[word] += 1 #이미 있으면 1증가
    else:
        counts[word] = 1    #처음 나왔으면 1로 시작

print(counts)
#{'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}