import json
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"

reviews = [
    "배송이 정말 빨랐어요. 만족합니다!",
    "포장이 찢어져서 왔어요. 실망이에요.",
    "그냥 평범해요. 가격만큼 하는 것 같아요.",
]

PROMPT = """아래 리뷰를 분석해서 JSON만 출력해.
형식: {{"sentiment": "positive | negative | neutral", "reason": "한 문장"}}
리뷰: {review}"""

rows = []
for review in reviews:
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT.format(review=review),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            max_output_tokens=300,
        ),
    )
    try:
        result = json.loads(response.text)
    except json.JSONDecodeError:
        result = {"sentiment": "error", "reason": response.text}
    rows.append({"review": review, **result})

df = pd.DataFrame(rows)
print(df)
df.to_csv("review_results.csv", index=False, encoding="utf-8-sig")
