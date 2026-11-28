import os

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.deepseek import DeepSeek

from services.knowledge_service import knowledge_service


load_dotenv()


# =============
# 1. 定义知识库检索工具
# =============
def search_knowledge(question: str) -> str:
    """
    搜索机器人知识库，返回与问题相关的技术文档。
    args:
        question: 需要检索的机器人技术问题.
    returns:
        检索到的相关知识及其来源ID.
    """
    print(f"\n[Tool] 正在检索知识库：{question}")

    results = knowledge_service.search_documents(
        question=question,
        top_k=3,
        min_similarity=0.5
    )
    if not results:
        return "知识库中没有相关资料"

    context = [
        f"文档ID：{item['id']}\n相似度：{round(item['similarity'], 4)}\n内容：{item['content']}"
        for item in results
    ]
    return "\n\n".join(context)


agent = Agent(
    name="机器人技术支持助手",
    model=DeepSeek(
        id="deepseek-chat",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url=os.getenv(
            "DEEPSEEK_BASE_URL",
            "https://api.deepseek.com",
        )
    ),
    tools=[
        search_knowledge
    ],
    # agent指令
    instructions=[
        "你是一个专业的机器人技术支持助手。",
        "回答机器人技术问题前，必须先调用 search_knowledge 工具。",
        "请优先根据知识库检索结果回答问题。",
        "回答时尽可能提供相关文档 ID。",
        "如果知识库没有相关信息，请明确说明知识库中没有找到相关资料。",
        "不要编造机器人操作步骤、设备参数或故障处理流程。",
        "使用中文回答。",
    ],
    markdown=True,
)


class RagService:
    def chat(self, question: str):
        response = agent.run(question)
        return response.content


rag_service = RagService()






