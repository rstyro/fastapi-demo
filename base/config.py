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