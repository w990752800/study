
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage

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

messages = [
    SystemMessage("你是一个专业的数学老师。"),
    HumanMessage("1+1=?"),
    AIMessage("2"),
    HumanMessage("我刚才问什么问题了？")
]


response = model.invoke(messages)

print(f"结果是{response.content}")


