from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"

response = client.models.generate_content(
    model=MODEL,
    contents="for문이 뭐야?",
    config=types.GenerateContentConfig(
        system_instruction="너는 초보자에게 파이썬을 가르치는 친절한 선생님이야. 항상 예시 코드를 함께 보여줘.",
        max_output_tokens=1000,
    ),
)

print(response.text)
