import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
print(response.status_code)
data = response.json()
print(data["title"])


import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("MY_API_KEY")
print("키 불러옴" if key else "키없음")
