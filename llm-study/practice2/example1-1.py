import json
import os

HISTORY_FILE = "chat_history.json"

def load_history() -> list[dict]:
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_history(message: list[dict]) -> None:
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(message, f, ensure_ascii=False, indent=2)

# 실행할 때마다 대화 내역이 파일에 누적
history = load_history()
history.append({"role": "user", "content":f"{len(history) + 1}번째 기록 입니다."})
save_history(history)

print(f"저장완료 총 {len(history)}개의 기록이 {HISTORY_FILE}에 있습니다.")