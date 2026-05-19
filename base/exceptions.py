from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from base.response import fail
from base.logging import setup_logging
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


# 全局异常捕获
def register_exception_handlers(app: FastAPI):
    @app.exception_handler(BizError)
    async def biz_exception_handler(request: Request, exc: BizError):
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