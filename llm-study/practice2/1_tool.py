# 2-1 파일 읽고 쓰기

with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("첫째 줄 \n 둘째 줄\n")

with open("memo.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(text)


# 2-2 JSON
#API 는 거의 Json으로 주고 받음 => 파이썬 딕셔너리와 모양이 거의 같음.

import json

data = {"name":"민수","scores":[90, 85]}

text = json.dumps(data, ensure_ascii=False, indent=2)
back = json.loads(text)

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

reply = '{"sentiment": "negative", "reason":"포장 상태가 나쁘다고함"}'
result = json.loads(reply)
print(result["sentiment"])
