# 제미나이 api사용중
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.8-flash"

response = client.models.generate_content(
    model=MODEL, contents="파이썬 리스트를 한 문장으로 설명해줘"
)
print(response.text)
print(
    response.usage_metadata.prompt_token_count,
    response.usage_metadata.candidates_token_count,
)
