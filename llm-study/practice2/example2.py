# 공개 API에서 데이터를 받아 걸러서 저장
import json
import requests

try:
    response = requests.get("https://jsonplaceholder.typicode.com/todos", timeout=10)
    response.raise_for_status()
    todos = response.json()
except requests.RequestException as e:
    print("요청 실패:", e)
    todos = []


done = [t for t in todos if t["completed"]]
print(f"전체 {len(todos)}개 중 완료 {len(done)}개")

with open("done_todos.json", "w", encoding="utf-8") as f:
    json.dump(done, f, ensure_ascii=False, indent=2)
