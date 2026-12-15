# 챗봇 업그레이드 하는 예시
# 예시 1.
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"

SYSTEM = "너는 친절한 한국어 도우미야"
history = []
total_in = 0
total_out = 0

while True:
    user_input = input("나: ").strip()
    if user_input in ("quit", "exit"):
        break
    if user_input == "/reset":
        history = []
        print("(대화를 초기화 했어요)")
        continue
    if user_input == "/usage":
        print(f"(누적 토큰: 입력 {total_in} / 출력 {total_out})")
        continue
    if user_input == "":
        continue

    history.append(
        types.Content(role="user", parts=[types.Part.from_text(text=user_input)])
    )
    try:
        print("AI: ", end="")
        chunks = []
        last_chunk = None
        for chunk in client.models.generate_content_stream(
            model=MODEL,
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM,
                max_output_tokens=1000,
            ),
        ):
            if chunk.text:
                print(chunk.text, end="", flush=True)
                chunks.append(chunk.text)
            last_chunk = chunk
        print()
    except APIError as e:
        print("API 오류:", e)
        history.pop()
        continue

    answer = "".join(chunks)
    history.append(
        types.Content(role="model", parts=[types.Part.from_text(text=answer)])
    )

    if last_chunk and last_chunk.usage_metadata:
        total_in += last_chunk.usage_metadata.prompt_token_count or 0
        total_out += last_chunk.usage_metadata.prompt_token_count or 0
    print("AI:", answer)
