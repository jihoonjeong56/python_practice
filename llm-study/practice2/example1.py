import json
import os

FILE = "todos.json"


def load_todos():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


todos = load_todos()
todos.append({"task": "파이썬 공부", "done": True})
save_todos(todos)

print(f"할 일 {len(todos)}개:")
for t in todos:
    print("-", t["task"], "(완료)" if t["done"] else "(미완료)")
