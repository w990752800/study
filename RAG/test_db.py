import os
import psycopg

from dotenv import load_dotenv


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def main():
    # 连接 PostgreSQL
    with psycopg.connect(DATABASE_URL) as conn:

        # 创建游标
        with conn.cursor() as cursor:
            # 查询 PostgreSQL 版本
            cursor.execute("SELECT version()")

            version = cursor.fetchone()

            print("PostgreSQL 版本:")
            print(version[0])

            cursor.execute("""
                SELECT extname, extversion
                FROM pg_extension
                WHERE extname = 'vector'
            """)

            result = cursor.fetchone()
            print(f"pgvector:{result}")

if __name__ == "__main__":
    main()




