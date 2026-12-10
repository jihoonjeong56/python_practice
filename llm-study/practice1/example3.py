# 예시 3 챗봇 뼈대(가짜 답변 버전)
# 아직 LLM 을 연결하지 않았지만 5단계 챗봇과 구조가 같은 프로그램.
message = []

while True:
    user_input = input("나: ").strip()

    if user_input == "quit":
        break
    if user_input == "":
        continue

    message.append({"role": "user", "content": user_input})

    reply = f"'{user_input}'라고 하셨네요"
    message.append({"role":"assistant", "content":reply})
    print("봇:", reply)

print(f"대화 {len(message)}개 메시지를 주고 받았어요")