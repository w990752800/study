import os
from dotenv import load_dotenv


from agno.agent import Agent
from agno.models.deepseek import DeepSeek


load_dotenv()


def get_robot_status() -> dict:
    """ 查询机器人当前运行状态 """
    return {
        "power": True,
        "enabled": True,
        "estop": False,
        "battery": 85,
    }

def robot_power_on() -> str:
    """ 机器人上电（演示函数，不连接真实设备） """
    return "机器人上电成功(模拟)"

agent = Agent(

    model=DeepSeek(

        id="deepseek-v4-flash",

        api_key=os.getenv("DEEPSEEK_API_KEY"),

        base_url=os.getenv("DEEPSEEK_BASE_URL"),

        use_thinking=False,

    ),

    tools=[

        get_robot_status,

        robot_power_on,

    ],

    instructions="""

    你是机器人智能助手。

    可以查询机器人状态。

    本示例中的上电工具仅用于模拟演示。

    """,
#    debug_mode=True,

    markdown=True,

)


agent.print_response(
    "帮我查询一下机器人当前状态",
    stream=True
)
