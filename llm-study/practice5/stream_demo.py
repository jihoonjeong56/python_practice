# 답변 전체를 기다리지 않고 생성되는 조각(chunk)마다 바로 출력.

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"

for chunk in client.models.generate_content_stream(
    model=MODEL,
    contents="파이썬의 장점을 3가지 알려줘",
):
    if chunk.text:
        print(chunk.text, end="", flush=True)
print()
