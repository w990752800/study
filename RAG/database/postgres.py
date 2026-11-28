import os

import psycopg


from dotenv import load_dotenv
from pgvector.psycopg import register_vector

load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    conn = psycopg.connect(DATABASE_URL)
    register_vector(conn)
    return conn

def init_database():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS robot_knowledge (
                    id BIGSERIAL PRIMARY KEY,
                    content TEXT NOT NULL,
                    embedding VECTOR(512) NOT NULL,
                    created_at TIMESTAMPTZ DEFAULT NOW()
                )
            """)
        conn.commit()

    print("数据库初始化完成")

