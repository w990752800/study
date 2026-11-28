import os
from dotenv import load_dotenv

from agno.agent import Agent
from agno.team import Team
from agno.models.deepseek import DeepSeek


load_dotenv()

model = DeepSeek(
        id="deepseek-v4-flash",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url=os.getenv("DEEPSEEK_BASE_URL"),
        use_thinking=False,
)

# === 工具 ===
def get_robot_status() -> dict:
    """查询机器人运行状态"""
    return {
        "power": True,
        "enabled": True,
        "battery": 85,
    }

def get_robot_error() -> dict:
    """查询机器人故障信息"""
    return {
        "error_code": 1001,
        "message": "左臂关节通信异常"
    }

# === Agent 1 ===
status_agent = Agent(
    name="状态查询专家",
    role="负责查询机器人运行状态",
    model=model,
    tools=[
        get_robot_status,
    ],
    instructions="你负责机器人状态查询",
)

# === Agent 2 ===
error_agent = Agent(
    name="故障诊断专家",
    role="负责查询和分析机器人故障",
    model=model,
    tools=[get_robot_error],
    instructions="你负责机器人故障诊断",
)

team = Team(
    name="机器人专家团队",
    model=model,
    members=[
        status_agent,
        error_agent
    ],
    instructions="""
    你是机器人专家团队的负责人。
    根据用户的问题，
    将任务分配给合适的专家。
    如果涉及多个领域，
    可以让多个专家协作。
    """
)

team.print_response(
    "帮我检查机器人状态, 并分析当前故障"
)