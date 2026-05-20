# FastAPI 入门到精通：从零构建高性能 Python Web API

## 前言

在 Python Web 框架的版图中，FastAPI 以其惊人的增长速度迅速崛起。截至 2025 年，FastAPI 在 GitHub 上已拥有超过 80k Stars，增长曲线甚至超越了 Flask 和 Django。作为一款基于 Python 3.7+ 的现代 Web 框架，FastAPI 凭借**类型提示驱动、自动生成 API 文档、原生异步支持**等核心特性，已成为构建 REST API 和微服务的首选框架之一。微软、Netflix、滴滴等公司均在生产环境中采用 FastAPI。

我们来系统性地学习 FastAPI，从基础入门到实战进阶，覆盖路由、请求处理、数据验证、依赖注入、异步、数据库集成、WebSocket、后台任务、测试及部署等核心内容，助力你全面掌握 FastAPI 开发技能。




## 第一部分：FastAPI 是什么？

### 1.1 核心特性

FastAPI 是一个基于 Python 的类型提示构建的现代 Web 框架，其主要特性包括：

- **高性能**：基于 Starlette（异步 Web 框架）和 Pydantic（高性能数据校验），性能可媲美 Node.js 和 Go 框架。
- **自动生成 API 文档**：无需编写额外文档，FastAPI 会自动生成 Swagger UI（`/docs`）和 ReDoc（`/redoc`）交互式文档。
- **数据验证**：利用 Pydantic 模型自动校验请求和响应数据，减少手动错误检查。
- **原生异步支持**：完全支持 `async/await`，便于处理高并发 I/O 密集型任务。
- **依赖注入系统**：提供灵活强大的依赖注入机制，用于权限校验、数据库会话管理、Token 校验等横切关注点。
- **类型安全**：基于 Python 类型提示，IDE 自动补全和类型检查体验极佳。

### 1.2 与其他框架的对比

| 特性 | FastAPI | Flask | Django |
|------|---------|-------|--------|
| 性能 | 极高（接近 Go/Node.js） | 中等 | 中等 |
| 异步支持 | 原生 async/await | 需扩展 | 部分支持 |
| 自动文档 | 内置 Swagger/ReDoc | 需插件 | 需插件 |
| 数据验证 | Pydantic（内置） | 需插件 | 内置 Form/Model |
| ORM 集成 | 无内置（可集成 SQLAlchemy） | 无内置 | 内置 ORM |
| 学习曲线 | 中等 | 低 | 高 |

### 1.3 适用场景

FastAPI 尤其适合以下场景：
- RESTful API 开发
- 微服务架构
- 机器学习和数据科学 API 服务
- 实时 WebSocket 应用
- 需要高并发 I/O 处理的应用




## 第二部分：快速入门

### 2.1 环境准备

首先确保 Python 版本 ≥ 3.7。推荐使用虚拟环境来隔离项目依赖：

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（Linux/macOS）
source venv/bin/activate

# 激活虚拟环境（Windows）
venv\Scripts\activate


# 导出依赖
pip freeze > requirements.txt
```

### 2.2 安装 FastAPI 和 Uvicorn

Uvicorn 是一个高性能的 ASGI 服务器，用于运行 FastAPI 应用：

```bash
pip install fastapi uvicorn[standard]
```

> 💡 `uvicorn[standard]` 会安装额外的推荐依赖，包括 `watchfiles`（热重载）、`websockets`（WebSocket 支持）等。

### 2.3 第一个 FastAPI 应用

创建 `main.py` 文件：

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Hello World"}
```

### 2.4 运行应用

使用 Uvicorn 启动服务：

```bash
uvicorn main:app --reload
```

- `main:app`：`main` 是模块名（文件名），`app` 是 FastAPI 实例变量名
- `--reload`：代码变更时自动重启，仅建议开发环境使用

### 2.5 自动生成的 API 文档

启动应用后，访问以下地址即可查看自动生成的交互式 API 文档：

- **Swagger UI**：http://127.0.0.1:8000/docs - 可交互式测试 API
- **ReDoc**：http://127.0.0.1:8000/redoc - 结构化的 API 文档

### 2.6 添加带参数的路径操作

```python
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

在这个例子中：
- `item_id` 是**路径参数**，类型为 `int`，自动校验和转换
- `q` 是**查询参数**，类型为 `str`，默认值为 `None`

访问 `http://127.0.0.1:8000/items/123?q=hello` 会返回 `{"item_id": 123, "q": "hello"}`。



### 2.7 配置中心
统一管理：

- 环境变量
- 数据库地址
- Redis
- 开关配置
- .....


防止 硬编码

#### 安装依赖

```bash
pip install python-dotenv pydantic-settings
```

#### 新建配置文件

```bash
# 文件：base/config.py

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 基础
    APP_NAME: str = "FastAPI Demo"
    DEBUG: bool = True

    # 服务
    HOST: str = "127.0.0.1"
    PORT: int = 8000

    # 数据库（示例）
    DATABASE_URL: str = Field(
        default="sqlite:///./app.db",
        description="数据库连接串"
    )

    # JWT（示例）
    SECRET_KEY: str = "super-secret-key"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# 全局单例
settings = Settings()
```

可以配置 .env 环境变量文件

```bash
APP_NAME=MyProject
DEBUG=true
DATABASE_URL=mysql://root:123456@localhost:3306/test
SECRET_KEY=really-secret-key
```



#### 使用方式

```python
from base.config import settings

@app.get("/info")
def info():
    return {
        "app": settings.APP_NAME,
        "debug": settings.DEBUG
    }
```


### 2.8 接口统一返回格式

```python
# 文件：base/response.py 
# 接口统一返回格式
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar("T")

class R(BaseModel, Generic[T]):
    code: int = 0
    msg: str = "success"
    data: Optional[T] = None

# 成功响应
def ok(data: T = None, msg: str = "success") -> R[T]:
    return R(code=0, msg=msg, data=data)

# 失败响应
def fail(code: int, msg: str) -> R[None]:
    return R(code=code, msg=msg, data=None)
```

#### 使用示例



```python
from fastapi import APIRouter
# 导入方法
from base.response import ok

router = APIRouter()

@router.get("/helloWorld")
def read_root():
    return ok({"message": "Hello World"})
```



### 2.9 日志配置

```python
# 文件：base/logging.py
import logging
import sys

# 日志格式
LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | "
    "%(filename)s:%(lineno)d | %(message)s"
)

# 日志配置
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format=LOG_FORMAT,
        handlers=[
            logging.FileHandler("app.log", encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
        force=True,  # Python 3.8+
    )
```





### 2.10 全局异常捕获

```python
# 文件：base/exceptions.py
from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from base.response import fail
import logging

log=logging.getLogger(__name__)

class BizError(Exception):
    def __init__(
            self,
            code: int,
            msg: str,
            status_code: int = 200
    ):
        self.code = code
        self.msg = msg
        self.status_code = status_code

# 通用错误码
class ErrorCode:
    PARAM_ERROR = 40000
    UNAUTHORIZED = 40100
    FORBIDDEN = 40300
    NOT_FOUND = 40400
    SYSTEM_ERROR = 50000


# 注册全局异常捕获
def register_exception_handlers(app: FastAPI):
    @app.exception_handler(BizError)
    async def biz_exception_handler(request: Request, exc: BizError):
        # 日志打印
        log.warning(
            "业务异常 | path=%s | code=%s | msg=%s",
            request.url.path,
            exc.code,
            exc.msg,
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=fail(exc.code, exc.msg).dict()
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        # logger.exception()会 自动打印堆栈
        log.exception("系统异常 | path=%s", request.url.path)
        return JSONResponse(
            status_code=500,
            content=fail(ErrorCode.SYSTEM_ERROR, "系统异常").dict()
        )
```

#### 使用方式



```python
# 文件：main.py
from fastapi import FastAPI
from base.response import ok,R
from base.exceptions import register_exception_handlers
from base.logging import setup_logging


# 创建应用实例
app = FastAPI()

# 注册全局异常铺货
register_exception_handlers(app)

# 配置日志
setup_logging()

@app.get("/",response_model=R)
async def read_root():
    return ok({"Hello World"})
```





## 第三部分：HTTP 请求处理

### 3.1 路径参数

路径参数是 URL 路径的一部分，使用大括号声明：

```python
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}

@app.get("/files/{file_path:path}")
async def get_file(file_path: str):
    # :path 用于捕获包含斜杠的完整路径
    return {"file_path": file_path}
```

### 3.2 查询参数

查询参数位于 URL 的 `?` 之后，使用 `key=value` 形式。路径函数中未声明为路径参数的参数会自动被解析为查询参数：

```python
@app.get("/search/")
async def search_items(q: str, skip: int = 0, limit: int = 10):
    return {"q": q, "skip": skip, "limit": limit}
```

访问 `/search/?q=python&limit=20` 时，`q="python"`、`skip=0`、`limit=20`。

### 3.3 请求体与 Pydantic 模型

使用 Pydantic 模型定义请求体的数据结构，实现自动验证和序列化：

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str               # 必填：商品名称
    description: str | None = None  # 可选：商品描述
    price: float            # 必填：商品价格
    tax: float | None = None        # 可选：税费

@app.post("/items/")
async def create_item(item: Item):
    # FastAPI 自动验证请求体，如果格式错误返回清晰的错误信息
    total = item.price + (item.tax or 0)
    return {"item_name": item.name, "total": total}
```

Pydantic 模型支持复杂的嵌套结构、字段验证、默认值设置等高级功能。

### 3.4 请求头和 Cookie

```python
from fastapi import Header, Cookie

@app.get("/info/")
async def get_info(
    user_agent: str = Header(None),
    session_id: str | None = Cookie(None)
):
    return {"user_agent": user_agent, "session_id": session_id}
```

### 3.5 响应模型与状态码

使用 `response_model` 过滤响应数据，避免泄露敏感信息：

```python
from pydantic import BaseModel

class UserOut(BaseModel):
    username: str
    email: str

class UserInDB(UserOut):
    hashed_password: str

@app.post("/users/", response_model=UserOut, status_code=201)
async def create_user(user: UserInDB):
    # 即使 user 包含 hashed_password，响应中也只会返回 username 和 email
    return user
```

### 3.6 HTTP 异常处理

```python
from fastapi import HTTPException

items_db=[1,6,8]
@router.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return ok(items_db[item_id])
```


### 3.7 文件上传

#### 安装依赖

```bash
# 表单依赖
pip install python-multipart
```

#### 使用示例

```python
import shutil
import os
from fastapi import APIRouter, UploadFile,Form,File
from base.response import ok
from typing import Annotated

router = APIRouter()

# 校验User 参数
@router.post("/uploadFile")
async def upload_file(file: UploadFile):
    # 创建文件夹
    os.makedirs("uploads",exist_ok=True)
    # 将上传的文件保存到指定路径
    with open(f"uploads/{file.filename}", "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return ok({
        "filename": file.filename,          # 文件名
        "content_type": file.content_type,  # 文件 MIME 类型
        "size": file.size,                  # 文件大小（字节）
    })

# 多个文件上传
@router.post("/upload_files")
async def upload_files(files: Annotated[list[UploadFile], File()]):
    # 创建文件夹
    os.makedirs("uploads",exist_ok=True)
    if files:
        for file in files:
            # 将上传的文件保存到指定路径
            with open(f"uploads/{file.filename}", "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
    return ok({
        "filename": file.filename,          # 文件名
        "content_type": file.content_type,  # 文件 MIME 类型
        "size": file.size,                  # 文件大小（字节）
    })


```

#### 表单与文件混合上传

```python

# 表单与文件混合上传
@router.post("/items")
async def create_item(
        # 表单字段
        name: str = Form(...),
        description: str | None = Form(None),
        # 文件上传
        file: UploadFile | None = None,):
    result = {"name": name, "description": description}
    if file:
        result["filename"] = file.filename
    return ok(result)
```




## 第四部分：Pydantic 数据验证深入

Pydantic 是 FastAPI 的核心依赖，用于数据校验和序列化。它让你使用标准的 Python 类型注解来定义数据模型，自动完成数据校验、类型转换和文档生成。

### 4.1 字段验证

```python
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    age: int = Field(ge=0, le=150, description="年龄")
    email: str = Field(..., pattern=r"^[^@]+@[^@]+\.[^@]+$")
    
    @field_validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('must be alphanumeric')
        return v
```



与路径操作函数中使用 `Query`、`Path` 声明校验的方式一样，Pydantic 模型内部使用 `Field` 声明字段校验

**`Field` 支持的校验参数**：

| 参数类型   | 参数          | 说明           |
| :--------- | :------------ | :------------- |
| 字符串校验 | `min_length`  | 最小长度       |
|            | `max_length`  | 最大长度       |
|            | `pattern`     | 正则表达式匹配 |
| 数值校验   | `gt`          | 大于           |
|            | `ge`          | 大于等于       |
|            | `lt`          | 小于           |
|            | `le`          | 小于等于       |
| 元数据     | `title`       | 字段标题       |
|            | `description` | 字段描述       |

> 注意 `Field` 从 `pydantic` 导入，而不是从 `fastapi` 导入。这与 `Query`、`Path` 等从 `fastapi` 导入不同。





### 4.2 嵌套模型

```python
class Address(BaseModel):
    city: str
    street: str
    zipcode: str

class UserWithAddress(BaseModel):
    name: str
    addresses: List[Address]  # 地址列表
```

### 4.3 可选字段与模型配置

```python
from pydantic import BaseModel,Field,field_validator,ConfigDict

class Item(BaseModel):
    name: str               # 必填：商品名称
    description: str | None = None  # 可选：商品描述
    price: float            # 必填：商品价格
    tax: float | None = None        # 可选：税费
    # Pydantic v2 的配置方式
    model_config = ConfigDict(
        json_schema_extra={  # 在 API 文档中显示示例
            "examples": [
                {
                    "name": "Foo",
                    "description":"商品描述",
                    "price": 35.4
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
    print(item_dict)       # {'name': 'Foo', 'description': '商品描述', 'price': 35.4, 'tax': None}

    # 序列化为 JSON 字符串
    item_json = item.model_dump_json()
    print(item_json)       # '{"name":"Foo","description":null,"price":45.2,"tax":null}'

    return ok(item_dict)
```







## 第五部分：依赖注入

依赖注入（Dependency Injection）是 FastAPI 的“灵魂”所在。它的核心思想是：**你声明需要什么依赖，框架自动为你准备好并注入**。这种机制显著降低了代码耦合度，提升了可测试性和可维护性。

### 5.1 函数依赖

函数依赖是最常用的依赖形式，代码复用性强：

```python
from fastapi import Depends,FastAPI,HTTPException

FAKE_USERS = {"alice": "pass123", "bob": "secret456"}

def verify_user(name: str, password: str) -> dict:
    """校验用户凭据，返回用户信息"""
    if name in FAKE_USERS and FAKE_USERS[name] == password:
        return {"username": name, "is_valid": True}
    raise HTTPException(status_code=401, detail="Unauthorized")

app = FastAPI()

@app.get("/profile")
def get_profile(current_user: dict = Depends(verify_user)):
    return {"message": f"Hello, {current_user['username']}!"}
```

### 5.2 类依赖

当依赖需要配置参数或维护状态时，类更加合适：

```python
from typing import Annotated
from fastapi import Depends, FastAPI

app = FastAPI()


# 用类声明依赖
class CommonQueryParams:
    def __init__(self, q: str | None = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit


# 使用类作为依赖
@app.get("/items/")
async def read_items(commons: Annotated[CommonQueryParams, Depends()]):
    return {"q": commons.q, "skip": commons.skip, "limit": commons.limit}
```

> 当 `Depends()` 不传入参数时，FastAPI 会自动使用参数的类型注解（`CommonQueryParams`）作为依赖



### 5.3 依赖注入的作用域

FastAPI 支持多级依赖作用域：单接口级 → 路由级 → 全局级。

**路由级依赖**：对同一路由下的多个路径操作共享依赖：

```python
from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()


# 依赖：校验 API Key
async def verify_api_key(x_api_key: str = Header()):
    if x_api_key != "secret-key":
        raise HTTPException(status_code=400, detail="X-API-Key invalid")


# 在装饰器中使用依赖，不需要返回值
@app.get("/items/", dependencies=[Depends(verify_api_key)])
async def read_items():
    return [{"item": "Foo"}]


# 对整个路由组使用依赖
@app.get("/users/", dependencies=[Depends(verify_api_key)])
async def read_users():
    return [{"user": "Bar"}]
```

**全局级依赖**（应用启动/关闭）：

```python
from contextlib import asynccontextmanager

# 全局依赖
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时：初始化数据库连接池、Redis 等
    print("Application starting...")
    yield
    # 关闭时：清理资源
    print("Application shutting down...")

app = FastAPI(lifespan=lifespan)
```




## 第六部分：异步编程与后台任务

### 6.1 async/await 基础

FastAPI 使用 Python 的 `async/await` 语法支持异步编程。定义异步函数只需在 `def` 前加 `async` 关键字：

```python
import asyncio

@app.get("/async-example")
async def async_endpoint():
    # 模拟异步 I/O 操作，如数据库查询、API 调用等
    await asyncio.sleep(1)
    return {"message": "This was async!"}
```

### 6.2 何时用 async vs 普通 def？

- **使用 `async def`**：函数内部需要调用 `await`（如异步数据库调用、网络请求）
- **使用普通 `def`**：函数执行 CPU 密集型操作，或使用普通的同步库

FastAPI 会自动将普通函数放入线程池中执行，不会阻塞事件循环。

### 6.3 BackgroundTasks 后台任务

`BackgroundTasks` 允许在 HTTP 响应返回给客户端后继续执行任务，适合发送邮件、记录日志、数据处理等非关键操作：

```python
from fastapi import BackgroundTasks

def write_notification(email: str, message: str):
    with open("log.txt", "w") as f:
        f.write(f"notification for {email}: {message}")

@app.post("/send-notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_notification, email, "some notification")
    return {"message": "Notification sent in the background"}
```

后台任务的执行顺序与添加顺序一致，多个任务会在响应返回后依次执行。

**注意事项**：
- 后台函数中应避免同步阻塞操作（如 `time.sleep()`、同步网络请求），否则会阻塞整个后台任务链
- 推荐使用 `asyncio` + `async/await` 来重写后台任务函数
- 对于繁重的后台计算任务，建议使用 Celery、RabbitMQ、Redis 等专业的任务队列系统



### 6.4 依赖中注入 BackgroundTasks

BackgroundTasks 也可以直接在依赖中注入，系统会自动合并所有后台任务：

```python
def write_log(message: str):
    with open("log.txt", "a") as log:
        log.write(message)

def get_query(background_tasks: BackgroundTasks, q: str | None = None):
    if q:
        background_tasks.add_task(write_log, f"found query: {q}\n")
    return q

@app.post("/send-notification")
async def send_notification(
    background_tasks: BackgroundTasks,
    q: str = Depends(get_query)
):
    background_tasks.add_task(write_log, f"notification sent\n")
    return {"message": "Sent"}
```



## 第七部分：数据库集成

FastAPI 本身不内置 ORM，但可以与任何数据库工具集成，其中最常用的是 **SQLAlchemy**（异步 ORM）配合 **Alembic**（数据库迁移）。

### 7.1 安装依赖

```bash
pip install sqlalchemy

# mysql数据库依赖
pip install pymysql
```

### 7.2 配置数据库（database.py）

```python
# database.py
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from base.config import settings
import re

# SQLite 数据库（适合开发）
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL


# 数据库不存在时创建数据库
def create_database_if_not_exists():
    if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
        return

    match = re.match(r"mysql\+pymysql://(\w+):(\w+)@([^/]+)/(\w+)", SQLALCHEMY_DATABASE_URL)
    if match:
        user, password, host_port, db_name = match.groups()
        
        root_url = f"mysql+pymysql://{user}:{password}@{host_port}/"
        
        temp_engine = create_engine(root_url)
        with temp_engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
            conn.commit()
        temp_engine.dispose()


create_database_if_not_exists()

# 创建数据库引擎
# connect_args 仅 SQLite 需要，允许多线程访问
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # connect_args={"check_same_thread": False}
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 声明基类
class Base(DeclarativeBase):
    pass


# 获取session会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 7.3 获取数据库会话（依赖注入）

使用依赖注入为每个请求获取独立的数据库会话，并确保请求完成后自动关闭：

```python
# database.py 中添加
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 7.4 定义 ORM 模型（models.py）

```python
# 定义数据库表结构
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Text
from db.database import Base


class User(Base):
    __tablename__ = "users"  # 表名

    id = Column(Integer, primary_key=True, index=True)  # 主键，自增
    email = Column(String(255), unique=True, index=True)      # 唯一，建索引
    hashed_password = Column(String(255))                      # 哈希密码
    is_active = Column(Boolean, default=True)             # 是否活跃

```

### 7.5 定义 Pydantic 模型（schemas.py）

```python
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
```

### 7.6 在路由中使用数据库

```python
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from base.response import ok
from db import models, schemas, crud
from db.database import get_db

router = APIRouter()


# ===== 用户路由 =====
@router.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="邮箱已注册")
    return ok(crud.create_user(db=db, user=user))


@router.get("/users/")
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return ok(users)
```

### 7.7 数据库迁移（Alembic）

```bash
# 安装依赖
pip install alembic

# 初始化 Alembic
alembic init alembic


# 1、修改alembic/env.py，target_metadata 必须设置为模型的元数据
# 2、修改 alembic.ini 中的数据库连接：sqlalchemy.url=...s 


# 生成迁移脚本
alembic revision --autogenerate -m "create users table"

# 新建 空迁移
alembic revision -m "fake initial"


# 执行迁移
alembic upgrade head

# 回退一个版本
alembic downgrade -1

# 查看历史
alembic history

# 当前版本
alembic current

# 标记数据库为当前版本
alembic stamp head
```


## 第八部分：WebSocket 支持

WebSocket 是一种在 Web 应用中实现**双向实时通信**的协议，允许服务器主动向客户端推送数据。

### 8.1 基础 WebSocket 示例

```python
from fastapi import FastAPI, WebSocket,WebSocketDisconnect

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Message received: {data}")
    except WebSocketDisconnect:
        print("Client disconnected")
```

### 8.2 连接管理器

当需要向多个客户端广播消息时，需要一个连接管理器来跟踪所有活跃连接：

```python
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except WebSocketDisconnect:
                self.disconnect(connection)

manager = ConnectionManager()

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"User says: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast("User left the chat")
```

### 8.3 WebSocket 认证

浏览器无法在 WebSocket 握手时设置自定义请求头，这为认证带来挑战。通常有三种方案：

1. **查询参数**：token 出现在服务器日志中，建议使用短期有效的 token
2. **Cookie**：前端和后端共享同域名时，浏览器自动发送 Cookie
3. **首条消息认证**：先接受连接，要求第一条消息发送认证凭据

```python
@app.websocket("/ws/secure")
async def websocket_secure(websocket: WebSocket, token: str = Query(...)):
    # 使用查询参数传递 token
    user = verify_token(token)
    if not user:
        await websocket.close(code=4001)  # 自定义关闭码 4000-4999
        return
    await websocket.accept()
    # ... 正常逻辑
```

### 8.4 多工作进程扩展

默认的 `uvicorn main:app` 只有一个工作进程。使用 `--workers 4` 启动多个进程时，连接管理器会失效，因为不同进程的内存是隔离的。解决方案包括：

- **使用 Redis Pub/Sub** 在多个进程间同步消息
- **使用专用 WebSocket 网关服务**
- **限制为单进程 + 水平扩展（Kubernetes 多 Pod）**


## 第九部分：中间件

中间件是在请求到达路径操作函数之前和响应返回客户端之后执行的函数。

### 9.1 内置中间件：CORS

跨域资源共享（CORS）是最常用的中间件之一：

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://example.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 9.2 自定义中间件

```python
from fastapi import Request
import time

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```


## 第十部分：部署

### 10.1 生产级 Uvicorn 配置

开发时使用 `uvicorn main:app --reload`，生产环境需要更完善的配置：

```bash
# 多工作进程 + 自动管理进程
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

**工作进程数建议**：通常设置为 CPU 核心数 × 2 + 1。可使用 `multiprocessing.cpu_count()` 动态获取。

或使用 **Gunicorn** 作为进程管理器 + **UvicornWorker**：

```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000
```

**推荐配置**（使用环境变量）：

```bash
# 设置环境变量
export APP_ENV=production
export PORT=8000
export WORKERS=$(($(nproc) * 2 + 1))

# 启动服务
uvicorn main:app \
  --host 0.0.0.0 \
  --port $PORT \
  --workers $WORKERS \
  --log-level info \
  --access-log /var/log/fastapi/access.log \
  --error-log /var/log/fastapi/error.log
```

### 10.2 Docker 部署

创建 `Dockerfile`：

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./app /app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

构建并运行：

```bash
docker build -t fastapi-app .
docker run -d -p 8000:8000 fastapi-app
```

**优化的 Dockerfile**（多阶段构建 + 非 root 用户）：

```dockerfile
# 构建阶段
FROM python:3.11-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# 运行阶段
FROM python:3.11-slim

WORKDIR /app

# 创建非 root 用户
RUN useradd -m appuser

# 复制依赖
COPY --from=builder /root/.local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /root/.local/bin /usr/local/bin

# 复制应用代码
COPY ./app /app

# 切换用户
USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2"]
```

### 10.3 Docker Compose 部署

创建 `docker-compose.yml`：

```yaml
version: "3.8"

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - APP_ENV=production
      - DATABASE_URL=mysql://user:password@db:3306/app
    depends_on:
      - db
    restart: unless-stopped

  db:
    image: mysql:8.0
    volumes:
      - db_data:/var/lib/mysql
    environment:
      - MYSQL_ROOT_PASSWORD=secret
      - MYSQL_DATABASE=app
      - MYSQL_USER=user
      - MYSQL_PASSWORD=password
    restart: unless-stopped

volumes:
  db_data:
```

启动服务：

```bash
docker-compose up -d
```

### 10.4 Nginx 反向代理

创建 Nginx 配置文件 `/etc/nginx/sites-available/fastapi`：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # WebSocket 支持
    location /ws {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}
```

启用配置：

```bash
ln -s /etc/nginx/sites-available/fastapi /etc/nginx/sites-enabled/
nginx -t && systemctl reload nginx
```


## 总结

通过本文，我们从零开始系统地学习了 FastAPI 的方方面面：

| 阶段 | 核心内容 |
|------|----------|
| 入门 | 环境搭建、路由定义、请求响应处理、自动文档 |
| 核心 | Pydantic 数据验证、依赖注入系统 |
| 进阶 | 异步编程、后台任务、数据库集成、WebSocket |
| 完善 | 中间件、单元测试、安全认证 |
| 上线 | 生产部署、Docker 容器化 |

FastAPI 凭借其高性能、现代化设计和活跃的社区生态，已成为 Python Web 开发的首选框架之一。其类型提示驱动、自动文档生成和原生异步支持等特性，不仅提升了开发效率，也保证了代码的可维护性和可测试性。

