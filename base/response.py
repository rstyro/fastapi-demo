# 接口统一返回格式
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel
from fastapi.encoders import jsonable_encoder

T = TypeVar("T")

class R(BaseModel, Generic[T]):
    code: int = 0
    msg: str = "success"
    data: Optional[T] = None


def ok(data: T = None, msg: str = "success") -> R[T]:
    encoded_data = jsonable_encoder(data)
    return R(code=0, msg=msg, data=encoded_data)


def fail(code: int, msg: str, data: T = None) -> R[None]:
    encoded_data = jsonable_encoder(data)
    return R(code=code, msg=msg, data=encoded_data)