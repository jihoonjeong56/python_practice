# 2-5 클래스 기초
# 데이터와 긴으을 하나로 묶는 설계도. LLM 라이브러리를 사용하기위해 읽을 줄 알아야 함.

class Chatbot:
    def __init__(self, name):
        self.name = name
        self.history = []

    def say(self, text):
        self.history.append(text)
        return f"[{self.name}] {text}"

bot = Chatbot("도우미")
print(bot.say("안녕"))
print(bot.history)

# 2-6 타입 힌트
# 변수와 함수에 "이건 무슨타입" 이라고 적어두는 표기. 실행에는 영향이 없지만 코드를 읽기 쉽게 해 주고, LLM 라이브러리에서 자주 보임

def add(a: int, b: int) -> int:
    return a + b

def first_word(text: str) -> str:
    return text.split()[0]

item: list[str] = ["a","b"]