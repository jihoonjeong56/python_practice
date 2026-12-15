from google import genai

client = genai.Client()
MODEL = "gemini-3.8-flash"


def ask(question):
    context = "\n\n---\n\n".join(search(question))
    prompt = f"""아래 [자료]만 근거로 질문에 답해.
자료에 답이 없으면 "자료에서 찾을 수 없습니다"라고 말해.

[자료]
{context}

[질문]
{question}"""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
    )
    return response.text
