name = input("이름이 뭐에요?")
print(f"안녕하세요 , {name}님!")


# 1-1 변수와 자료형

name = "민수"  # 문자열(str)
age = 25  # 정수(int)
height = 175.5  # 실수(float)
is_student = True  # 불리언(bool)

print(name, age)
print(f"{name}은 {age}살입니다")  # f-string: 문자열 안에 변수 넣기
print(type(age))  # <class 'int'>

# 1-2 조건문
score = 85

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")

# 1-4 반복문
for i in range(3):
    print(i)

count = 0
while count < 3:
    print("count:", count)
    count += 1
