# FastAPI Demo

一个基于 FastAPI 的后端服务演示项目，展示了现代化的 API 开发最佳实践。

## 技术栈

- **框架**: FastAPI 0.136.1
- **语言**: Python 3.10+
- **数据库**: SQLite (可扩展至其他数据库)
- **部署**: Uvicorn
- **配置**: Pydantic Settings
- **日志**: Python logging 模块

## 项目结构

```
fastapi-demo/
├── api/                     # API 路由模块
│   └── helloworld.py        # Hello World 示例接口
├── base/                    # 基础模块
│   ├── config.py            # 配置管理
│   ├── exceptions.py        # 异常处理
│   ├── logging.py           # 日志配置
│   └── response.py          # 统一响应格式
├── main.py                  # 应用入口
├── requirements.txt         # 依赖列表
└── README.md               # 项目文档
```

## 功能特性

- ✅ 统一响应格式封装
- ✅ 全局异常处理
- ✅ 日志配置
- ✅ 配置管理（支持环境变量）
- ✅ RESTful API 示例

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行服务

使用启动脚本（自动从配置读取 HOST 和 PORT）：

```bash
python run.py
```

或者直接使用 uvicorn：

```bash
# 命令行参数指定 HOST 和 PORT
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
# 默认配置启动服务
uvicorn main:app --reload
```

### 3. 访问服务

- **API 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc

## API 接口

| 接口 | 方法 | 路径 | 描述 |
|------|------|------|------|
| 健康检查 | GET | / | 返回 Hello World |
| Hello World | GET | /api/hw/helloWorld | 返回消息 |
| 获取用户 | GET | /api/hw/user?user_id=1 | 根据用户ID获取用户 |

## 配置说明

配置文件通过环境变量或 `.env` 文件管理：

```env
APP_NAME=FastAPI Demo
DEBUG=True
HOST=127.0.0.1
PORT=8000
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your-secret-key
```

## 开发指南

### 添加新接口

1. 在 `api/` 目录下创建新的路由文件
2. 在 `main.py` 中注册路由

```python
from api.new_module import router as new_router
app.include_router(new_router, prefix="/api/new")
```

### 统一响应格式

使用 `base/response.py` 中的封装函数：

```python
from base.response import ok, fail

# 成功响应
return ok(data={"key": "value"})

# 失败响应
return fail(code=400, msg="错误信息")
```

### 自定义异常

使用 `base/exceptions.py` 中的异常类：

```python
from base.exceptions import BizError, ErrorCode

raise BizError(code=ErrorCode.NOT_FOUND, msg="资源不存在")
```
