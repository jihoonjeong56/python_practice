import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("MY_API_KEY")

if api_key:
    print("API 키 로드 성공 (앞 6자리):", api_key[:6] + "...")
else:
    print("API 키를 찾지 못했습니다. .env 파일을 확인하세요")