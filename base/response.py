from typing import Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar("T")

class R(BaseModel, Generic[T]):
    code: int = 0
    msg: str = "success"
    data: Optional[T] = None


def ok(data: T = None, msg: str = "success") -> R[T]:
    return R(code=0, msg=msg, data=data)


def fail(code: int, msg: str) -> R[None]:
    return R(code=code, msg=msg, data=None)