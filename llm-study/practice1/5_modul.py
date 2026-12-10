import random

print(random.randint(1, 10)) # 1~10 사이 무작위 정수(10 포함)
print(random.choice(["가위", "바위", "보"]))    # 목록에서 하나 무작위선택

from random import randint  # 필요한 기능만 가져오기
print(randint(1, 6))        #주사위

