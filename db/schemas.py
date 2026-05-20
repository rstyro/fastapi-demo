# 定义 API 的输入/输出数据结构
from pydantic import BaseModel, ConfigDict


# ===== 用户模型 =====
class UserBase(BaseModel):
    email: str


class UserCreate(UserBase):
    password: str          # 创建时需要密码


class UserOut(UserBase):
    id: int
    is_active: bool
    # from_attributes=True 让 Pydantic 能够从 SQLAlchemy 对象中读取数据。
    model_config = ConfigDict(from_attributes=True)  # 支持 ORM 对象


# ===== 商品模型 =====
class ItemBase(BaseModel):
    title: str
    description: str | None = None


class ItemCreate(ItemBase):
    pass


class ItemOut(ItemBase):
    id: int
    owner_id: int
    model_config = ConfigDict(from_attributes=True)