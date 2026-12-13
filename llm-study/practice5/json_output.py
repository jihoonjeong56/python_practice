import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"


prompt = """아래 리뷰를 분석해서 JSON만 출력해.
형식: {"sentiment": "positive | negative | neutral", "reason": "한 문장"}
리뷰: 배송은 빨랐는데 포장이 너무 엉망이었어요."""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json", max_output_tokens=500
    ),
)

try:
    result = json.loads(response.text)
    print(result["sentiment"], result["reason"])
except json.JSONDecodeError:
    print("JSON 파싱 실패. 재시도 필요: ", response.text)
