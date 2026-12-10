# 1-8 비교 연산자
while True:
    answer = input("종료하려면 q를 입력: ")
    if answer == "q":
        break
    print("입력한 값: ", answer)

print("끝!")


while True:
    text = input("입력(q=종료): ").strip()
    if text == "q":
        break
    if text == "":
        continue
    print("받은 글:", text)