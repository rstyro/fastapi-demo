from typing import Annotated

from fastapi import APIRouter,Depends,HTTPException,Header
from base.response import ok
from base.exceptions import BizError, ErrorCode


router = APIRouter()



FAKE_USERS = {"admin": "pass123", "root": "secret456"}

def verify_user(name: str, password: str) -> dict:
    # 校验用户凭据，返回用户信息
    if name in FAKE_USERS and FAKE_USERS[name] == password:
        return {"username": name, "is_valid": True}
    raise BizError(ErrorCode.UNAUTHORIZED,"Unauthorized")


@router.get("/user")
def get_profile(current_user: dict = Depends(verify_user)):
    return ok({"message": f"Hello, {current_user['username']}!"})


# 用类声明依赖
class CommonQueryParams:
    def __init__(self, q: str | None = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit


# 使用类作为依赖
@router.get("/items")
async def read_items(commons: Annotated[CommonQueryParams, Depends()]):
    return {"q": commons.q, "skip": commons.skip, "limit": commons.limit}


# 依赖：校验 API Key
async def verify_api_key(x_api_key: str = Header()):
    if x_api_key != "rstyro":
        raise HTTPException(status_code=400, detail="X-API-Key invalid")


# 在装饰器中使用依赖，不需要返回值
@router.get("/shareDepend1", dependencies=[Depends(verify_api_key)])
async def share_depend1():
    return ok([{"item": "Foo"}])


# 对整个路由组使用依赖
@router.get("/shareDepend2", dependencies=[Depends(verify_api_key)])
async def share_depend2():
    return ok([{"user": "Bar"}])