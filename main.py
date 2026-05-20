from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from base.response import ok, R
from base.exceptions import register_exception_handlers
from base.logging import setup_logging
from api.hello_world import router as hello_world
from api.exception_demo import router as exception_demo
from api.pydantic_demo import router as pydantic_demo
from api.upload_file_demo import router as upload_file_demo
from api.depends_demo import router as depends_demo
from api.background_tasks_demo import router as background_tasks_demo
from api.db_demo import router as db_demo
from api.middleware_demo import router as middleware_demo, log_middleware

from db.database import engine, Base


def init_db():
    # 创建表
    Base.metadata.create_all(bind=engine)


# 创建应用实例
app = FastAPI()

# 初始化数据库
init_db()

# 注册全局异常铺货
register_exception_handlers(app)


# 配置日志
setup_logging()

# 添加跨域 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册日志中间件
app.middleware("http")(log_middleware)

# 添加路由
app.include_router(hello_world,prefix="/api/hw")
app.include_router(exception_demo,prefix="/api/exception")
app.include_router(pydantic_demo,prefix="/api/pydantic")
app.include_router(upload_file_demo,prefix="/api/upload")
app.include_router(depends_demo,prefix="/api/depends")
app.include_router(background_tasks_demo,prefix="/api/back")
app.include_router(db_demo,prefix="/api/db")
app.include_router(middleware_demo,prefix="/api/middleware")



@app.get("/",response_model=R)
async def read_root():
    return ok("Hello World")