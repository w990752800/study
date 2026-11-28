from langchain_openai import ChatOpenAI

import os

from dotenv import load_dotenv


load_dotenv(override=True)


DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL")


deepseek_llm2 = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL,
    model="deepseek-v4-flash",
)

result = deepseek_llm2.invoke("1+1=?")
print(result)