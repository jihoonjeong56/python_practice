# 예외 처리과 웹 api 호출
import requests

def fetch_todo(todo_id: int) -> dict | None:
    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"[네트워크/API 오류] 요청에 시패했습니다.: {e}")
        return None

data = fetch_todo(1)
if data:
    print("가져온 제목: ", data["title"])