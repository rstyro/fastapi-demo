from fastapi import FastAPI
from base.response import ok,R
from api.helloworld import router as hw
from base.exceptions import register_exception_handlers
from base.logging import setup_logging


# 创建应用实例
app = FastAPI()

# 注册全局异常铺货
register_exception_handlers(app)

# 配置日志
setup_logging()

# 添加路由
app.include_router(hw,prefix="/api/hw")


@app.get("/",response_model=R)
async def read_root():
    return ok({"Hello World"})