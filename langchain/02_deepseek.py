from langchain_deepseek import ChatDeepSeek
import os


from dotenv import load_dotenv


# 将.env中的变量加载到环境变量中
load_dotenv(override=True)

DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL=os.getenv("DEEPSEEK_BASE_URL")

# 创建llm
deepseek_llm = ChatDeepSeek(
    api_key=DEEPSEEK_API_KEY,
    api_base=DEEPSEEK_BASE_URL,
    model_name="deepseek-v4-flash"
)

print(deepseek_llm.invoke("介绍一下你自己"))