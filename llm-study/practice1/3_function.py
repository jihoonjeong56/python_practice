# 1-5 함수
def add(a, b):
    return a + b

def greet(name, greeting="안녕하세요"): #기본값
    return f"{greeting}, {name}님"

print(add(2,4))
print(greet("민수"))

# 1-6 문자열 다루기

text = " Hello, World "
print(text.strip())     # 공백제거
print(text.lower())     # 소문자
print(text.split(","))  # ['    Hello', ' World ']
print("World" in text)  # True
print(" ".join(["a","b"]))  # a b

user_input = "  안녕하세요  "
cleaned = user_input.strip()
print(cleaned)
print(len(cleaned))

# 1-7 입력 받기와 숫자 변환
age_text = input("나이: ") # 25를 입력해도 "25"(문자열)
age = int(age_text)        # 25 (정수)
print (age + 1)

print(int("10") + 5)
print(str(10) + "개")