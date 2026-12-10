# 1-4 리스트와 딕셔너리
# Dictionary
fruits = ["사과", "바나나", "포도"]
fruits.append("딸기")
print(fruits[0])
print(len(fruits))
for f in fruits:
    print(f)

person = {"name": "민수", "age": 25}
print(person["name"])
person["city"] = "서울"

for key, value in person.items():
    print(key, value)

# 1-4-1 이거 기억 -> 메시지는 디셔너리의 리스트
messages = [
    {"role": "user", "content": "안녕"},
    {"role": "assistant", "content": "안녕하세요"},
]
print(messages[0]["content"])


