from langchain.chat_models import init_chat_model

import os

from dotenv import load_dotenv

import time
import asyncio



load_dotenv(override=True)


DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL=os.getenv("DEEPSEEK_BASE_URL")


model = init_chat_model(
    model="deepseek-v4-flash",
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL,
)

async def demo_async_invoke():

    start_time = time.perf_counter() # 记录开始时间
    async_task = asyncio.create_task(model.ainvoke("用一句话解释人工智能。"))

    for i in range(3):
        await asyncio.sleep(1)

    result = await async_task

    end_time = time.perf_counter()

    print(f">>> 模型返回: {result.content}")
    print(f"=== 总运行耗时: {end_time - start_time:.2f}s ===")


async def main():
    await demo_async_invoke()


if __name__ == "__main__":
    asyncio.run(main())