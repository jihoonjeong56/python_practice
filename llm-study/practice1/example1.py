# sample 1: 숫자 마히기
# 컴퓨터가 정한 1~100 사이 숫자를 맞힐때까지 "더 큰수", "더 작은수"를 알려줌

import random

secret = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("1~100 사이 숫자를 맞혀보세요: "))
    tries += 1

    if guess == secret:
        print(f"정답 {tries}번 만에 맞혔어요")
        break
    elif guess < secret:
        print("더 큰수입니다.")
    else:
        print("더 작은 수 입니다.")