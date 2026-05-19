# api/v1/demo.py
from fastapi import APIRouter
from base.response import ok
from base.exceptions import BizError, ErrorCode


router = APIRouter()

@router.get("/helloWorld")
def read_root():
    return ok({"message": "Hello World"})


@router.get("/user")
def get_user(user_id: int):
    if user_id != 1:
        raise BizError(
            code=ErrorCode.NOT_FOUND,
            msg="用户不存在"
        )
    return ok({"id": user_id})