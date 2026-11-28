

import os
from dotenv import load_dotenv


from agno.agent import Agent
from agno.models.deepseek import DeepSeek

load_dotenv()


agent = Agent(
    model=DeepSeek(
        id="deepseek-v4-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
        base_url=os.environ.get("DEEPSEEK_BASE_URL"),
        use_thinking=False,
    ),
    instructions="你是一个专业的机器人技术助手",
    markdown=True,
)

agent.print_response("请帮我写一个机器人控制的程序，要求使用Python语言，并且代码中包含详细的中文注释。")



