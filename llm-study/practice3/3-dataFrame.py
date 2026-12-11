# 3-3 pandas : 표 데이터 도구
# 엑셀 같은 표를 코드로 다룸. 학습용 데이터 정리와 평가 결과 분석에 쓰임
import pandas as pd

df = pd.DataFrame({
    "name": ["민수", "지아", "도윤", "서연"],
    "score": [90, 85, 70, 95],
    "class": ["A", "B", "A", "B"]
})

print(df.head())
print(df["score"].mean())
print(df[df["score"]>= 85])
print(df.groupby("class")["score"].mean())

df.to_csv("scores.csv", index=False)
loaded = pd.read_csv("scores.csv")