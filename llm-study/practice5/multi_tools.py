# 도구 두 개를 쓰는 어시스턴트
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"


def get_weather(city: str) -> str:
    """도시의 현재 날씨를 알려준다."""
    return f"{city}: 맑음, 21도"


def add(a: float, b: float) -> float:
    """두 숫자를 더한다."""
    return a + b


chat = client.chats.create(
    model=MODEL, config=types.GenerateContentConfig(tools=[get_weather, add])
)

response = chat.send_message("12.5 더하기 7은? 그리고 서울 날씨도 알려줘.")

print(response.text)
