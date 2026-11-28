from database.postgres import get_connection

from services.embedding_service import embedding_service

class KnowledgeService:
    def add_document(self, content: str):
        """
        添加知识
        """
        # 1. 文本向量化
        embedding = embedding_service.embed(content)

        # 2. 写入PostgreSQL
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO robot_knowledge
                    (content, embedding)
                    VALUES (%s, %s)
                    RETURNING id
                    """,
                    (content, embedding)
                )
                document_id = cursor.fetchone()[0]
            conn.commit()

        return document_id


    def search_documents(self, question: str, top_k: int = 3, min_similarity: float = 0.5):
        """
        根据问题检索相关知识
        :param question: 用户问题
        :param top_k: 返回最相似的 K 条
        :param min_similarity: 最低余弦相似度
        """
        # 1. 问题向量化
        question_embedding = embedding_service.embed(question)

        # 2. 查询PostgreSQL
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT
                        id,
                        content,
                        embedding <=> %s AS distance
                    FROM robot_knowledge
                    ORDER BY embedding <=> %s
                    LIMIT %s
                    """,
                    (
                        question_embedding,
                        question_embedding,
                        top_k
                    )
                )

                rows = cursor.fetchall()


        results = []
        for row in rows:
            distance = float(row[2])
            similarity = 1 - distance

            if similarity >= min_similarity:
                results.append({
                    "id": row[0],
                    "content": row[1],
                    "similarity": round(similarity, 4)
                })
        return results
            
    def delete_document(self, document_id: int):
        """
        删除知识
        """
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM robot_knowledge
                    WHERE id = %s
                    """,
                    (document_id,)
                )
                deleted_count = cursor.rowcount

            conn.commit()

        return deleted_count > 0

# 创建全局实例
knowledge_service = KnowledgeService()





