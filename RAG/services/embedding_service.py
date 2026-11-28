from sentence_transformers import SentenceTransformer

class EmbeddingService:
    def __init__(self):
        print("正在加载 Embedding 模型...")
        self.model = SentenceTransformer("BAAI/bge-small-zh-v1.5")
        print("Embedding 模型加载完成")

    def embed(self, text: str):
        """
        单条文本向量化
        """

        vector = self.model.encode(
            text,
            normalize_embeddings=True
        )

        return vector

    def embed_batch(self, texts: list[str]):
        """
        批量文本向量化
        """

        vectors = self.model.encode(
            texts,
            normalize_embeddings=True
        )

# 创建全局实例
embedding_service = EmbeddingService()