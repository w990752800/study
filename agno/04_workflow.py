from agno.agent import Agent
from agno.workflow import Workflow
from agno.workflow.step import Step
from agno.models.deepseek import DeepSeek

import os
from dotenv import load_dotenv

load_dotenv()

model = DeepSeek(
        id="deepseek-v4-flash",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url=os.getenv("DEEPSEEK_BASE_URL"),
        use_thinking=False,
)


# Agent 1：状态分析

status_agent = Agent(

    name="状态分析专家",

    model=model,

    instructions="""

    分析机器人运行状态。

    重点检查电源、使能、急停和电池。

    """,

)

# Agent 2：故障分析

error_agent = Agent(

    name="故障分析专家",

    model=model,

    instructions="""

    根据机器人状态分析可能存在的故障。

    不要编造故障代码或实时检测结果。

    """,

)



workflow = Workflow(
    name="机器人诊断流程",
    steps=[
        Step(
            name="状态分析",
            agent=status_agent
        ),
        Step(
            name="故障分析",
            agent=error_agent
        )
    ]
)

workflow.print_response(
    "机器人当前电量85%，已使能，没有急停，请分析状态"
)
