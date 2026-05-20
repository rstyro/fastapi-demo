from fastapi import APIRouter,HTTPException
from base.response import ok


router = APIRouter()

@router.get("/demo")
def demo(num: int):
    # 除以0 测试全局异常捕获
    result = num/0
    return ok({"result": result})

items_db=[1,6,8]
@router.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return ok(items_db[item_id])