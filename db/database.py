# database.py
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from base.config import settings
import re

# SQLite 数据库（适合开发）
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL


# 数据库不存在时创建数据库
def create_database_if_not_exists():
    if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
        return

    match = re.match(r"mysql\+pymysql://(\w+):(\w+)@([^/]+)/(\w+)", SQLALCHEMY_DATABASE_URL)
    if match:
        user, password, host_port, db_name = match.groups()
        
        root_url = f"mysql+pymysql://{user}:{password}@{host_port}/"
        
        temp_engine = create_engine(root_url)
        with temp_engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            conn.commit()
        temp_engine.dispose()


create_database_if_not_exists()

# 创建数据库引擎
# connect_args 仅 SQLite 需要，允许多线程访问
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # connect_args={"check_same_thread": False}
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 声明基类
class Base(DeclarativeBase):
    pass


# 获取session会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()