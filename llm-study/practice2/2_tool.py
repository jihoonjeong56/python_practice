# 2-3 리스트 컴프리헨션
# 반복문으로 리스트를 만드는 짧은 문법

numbers = [1,2,3,4,5]
squares = [n*n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]

# 2-4 예외처리

try:
    num = int(input("숫자: "))
    print(10 / num)
except ValueError:
    print("숫자가 아닙니다.")
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.")

while True:
    text = input("1~100 사이 숫자: ")
    try:
        guess = int(text)
        break
    except ValueError:
        print("숫자만 입력해 주세요")
print("입력한 숫자: ", guess)