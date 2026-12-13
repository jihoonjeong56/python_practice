# SDK는 파이썬 함수(타입 힌트와 docstring 포함)를 tools 리스트에 넣으면, 모델이 함수를 부르고 결과를 받아 최종 답변을 만드는 과정까지 자동으로 처리

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"


def get_weather(city: str) -> str:
    """도시 이름을 받아 현재 날씨를 반환한다.

    Args:
        city: 날씨를 확인할 도시 이름
    """
    return f"{city}: 맑음, 21도"# 실제로는 날씨 API를 호출


response = client.models.generate_content(
    model=MODEL,
    contents="부산 날씨 어때?",
    config=types.GenerateContentConfig(tools=[get_weather]),
)
print(response.text)
