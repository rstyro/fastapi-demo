from pydantic import BaseModel,Field,field_validator,ConfigDict
from fastapi import APIRouter
from base.response import ok,R

router = APIRouter()

class UserOut(BaseModel):
    username: str
    email: str

class UserInDB(UserOut):
    hashed_password: str


class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    age: int = Field(ge=0, le=150, description="年龄")
    email: str = Field(..., pattern=r"^[^@]+@[^@]+\.[^@]+$")

    # 用户名必须是字母或数字
    @field_validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('must be alphanumeric')
        return v

@router.post("/create_user", response_model=R[UserOut], status_code=201)
async def create_user(user: UserInDB):
    # 即使 user 包含 hashed_password，响应中也只会返回 username 和 email
    return ok(user)


# 校验User 参数
@router.post("/valida_user")
async def valida_user(user: User):
    return ok(user)

class Tag(BaseModel):
    name: str| None=None

class Item(BaseModel):
    name: str               # 必填：商品名称
    description: str | None = None  # 可选：商品描述
    price: float            # 必填：商品价格
    tax: float | None = None        # 可选：税费
    skus: list[Tag] | None=None
    # Pydantic v2 的配置方式
    model_config = ConfigDict(
        json_schema_extra={  # 在 API 文档中显示示例
            "examples": [
                {
                    "name": "Foo",
                    "description":"商品描述",
                    "price": 35.4,
                    "skus":[{'name':'精品'}]
                }
            ]
        }
    )

@router.post("/items")
async def create_item(item: Item):
    # 访问模型属性
    print(item.name)       # 直接访问属性
    print(item.price)      # 编辑器提供自动补全

    # 序列化为字典
    item_dict = item.model_dump()
    print(item_dict)       # {"name": "Foo", "description": None, "price": 45.2, "tax": None}

    # 序列化为 JSON 字符串
    item_json = item.model_dump_json()
    print(item_json)       # '{"name":"Foo","description":null,"price":45.2,"tax":null}'

    return ok(item_dict)