from sqlalchemy import text

from app.core.database import Base, engine

import app.models  # noqa: F401


def init_db():

    with engine.begin() as conn:
        conn.execute(
            text("CREATE EXTENSION IF NOT EXISTS vector")
        )

    Base.metadata.create_all(bind=engine)

    print("数据库初始化完成")


if __name__ == "__main__":
    init_db()