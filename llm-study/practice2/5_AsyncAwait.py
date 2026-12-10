# 2-9 async/await 맛보기
# LLM 호출은 응답이 오래검림. 기다리는 동안 다른 일을 하게 해 주는 것이 비동기. 지금은 이럼 모양이 있다 정도만 이해
import asyncio


async def task(name, seconds):
    await asyncio.sleep(seconds)
    return f"{name} 완료"


async def main():
    results = await asyncio.gather(task("A", 1), task("B", 1))
    print(results)


asyncio.run(main())
