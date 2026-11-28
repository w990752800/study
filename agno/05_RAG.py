import os

import chromadb

from dotenv import load_dotenv

from sentence_transformers import SentenceTransformer

from agno.agent import Agent

from agno.models.deepseek import DeepSeek


load_dotenv()

# 1. 加载向量模型
embedding_model = SentenceTransformer(
    "BAAI/bge-small-zh-v1.5"
)

# 2. 创建 Chroma 客户端
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="robot_knowledge"
)

# 3. 准备知识库
documents = [
    "机器人上电前需要确认急停状态正常。",
    "机器人使能前需要检查电源状态和安全条件。",
    "EtherCAT通信异常需要检查网线连接、从站供电和主站日志。",
    "机器人电池电量低时应及时充电。",
]

# 4. 文档向量化
embeddings = embedding_model.encode(
    documents
).tolist()

# 5. 写入向量数据库
collection.upsert(
    ids=[f"doc_{i}" for i in range(len(documents))],
    documents=documents,
    embeddings=embeddings,
)


# 6. 定义知识库检索工具
def search_robot_knowledge(query: str) -> str:
    """搜索机器人技术知识库"""

    query_embedding = embedding_model.encode(
        [query]
    )

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=2,
    )

    matched_docs = results["documents"][0]

    return "\n".join(matched_docs)


# 7. 创建 Agno Agent
agent = Agent(
    model=DeepSeek(
        id="deepseek-chat",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url=os.getenv(
            "DEEPSEEK_BASE_URL",
            "https://api.deepseek.com",
        ),
    ),
    tools=[search_robot_knowledge],
    instructions="""
    你是机器人技术助手。

    回答机器人技术问题时，先调用知识库搜索工具。

    优先根据检索到的内容回答。

    如果知识库没有相关信息，请明确说明。

    """,
    markdown=True,

)

# 8. 用户提问
agent.print_response(
    "机器人 EtherCAT 通信异常怎么解决？"
)











