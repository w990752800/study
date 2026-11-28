

from langchain.chat_models import init_chat_model

import os


from dotenv import load_dotenv

load_dotenv(override=True)

DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL=os.getenv("DEEPSEEK_BASE_URL")


model = init_chat_model(
    model="deepseek-v4-flash",
    model_provider="openai",
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL,
    temperature=0
)

for i in range(3):
    response = model.invoke("帮我写一首描述春天的七言绝句诗")
    print(response.content)


