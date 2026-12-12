from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.8-flash"
history = []

while True:
    user_input = input("나: ")
    if user_input.strip() in ("quit", "exit"):
        break

    history.append(
        types.Content(role="user", parts=[types.Part.from_text(text=user_input)])
    )
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction="너는 친절한 한국어 도우미야.",
                max_output_tokens=1000,
            ),
        )
    except APIError as e:
        print("API 오류:", e)
        history.pop()
        continue

    answer = response.text
    history.append(
        types.Content(role="model", parts=[types.Part.from_text(text=answer)])
    )
    print("AI:", answer)
