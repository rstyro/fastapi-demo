# 定义数据库表结构
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Text
from db.database import Base


class User(Base):
    __tablename__ = "users"  # 表名

    id = Column(Integer, primary_key=True, index=True)  # 主键，自增
    email = Column(String(255), unique=True, index=True)      # 唯一，建索引
    hashed_password = Column(String(255))                      # 哈希密码
    is_active = Column(Boolean, default=True)             # 是否活跃


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True,comment="标题")                   # 标题，建索引
    description = Column(Text,comment="描述")                          # 描述
    owner_id = Column(Integer, nullable=False,comment="用户ID")   # 用户ID，不能为空
