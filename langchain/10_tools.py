
from langchain.chat_models import init_chat_model

import os
from dotenv import load_dotenv

load_dotenv(override=True)

DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL=os.getenv("DEEPSEEK_BASE_URL")


model = init_chat_model(
    model="deepseek-v4-flash",
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL,
)

from langchain_core.tools import tool

@tool
def get_weather(city: str) -> str:
    """查询指定城市的天气信息。"""
    return "晴天，温度 15°C"

# 绑定工具
model_with_tools = model.bind_tools([get_weather])


result = model_with_tools.invoke("北京天气怎么样")

if result.tool_calls:
    print("AI 想调用工具：", result.tool_calls)
else:
    print("AI 直接回答：", result.content)

