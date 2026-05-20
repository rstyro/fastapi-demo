from fastapi.exceptions import RequestValidationError
from fastapi import Request, FastAPI,HTTPException
from fastapi.responses import JSONResponse
from base.response import fail
import logging
import traceback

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

def sanitize_errors(errors):
    clean = []
    for err in errors:
        item = {
            "loc": err.get("loc"),
            "msg": err.get("msg"),
            "type": err.get("type"),
        }

        ctx = err.get("ctx")
        if ctx:
            # 把 ValueError 转成字符串
            item["ctx"] = {
                k: str(v) if isinstance(v, Exception) else v
                for k, v in ctx.items()
            }

        clean.append(item)
    return clean


# ======================
# HTTP 异常
# ======================
async def http_exception_handler(request: Request, exc: HTTPException):
    log.warning(
        "HTTP 异常 | path=%s | status=%s | msg=%s",
        request.url.path,
        exc.status_code,
        exc.detail,
    )

    return JSONResponse(
        status_code=200,
        content=fail(
            code=exc.status_code,
            msg=str(exc.detail),
        ).model_dump(),
    )


# ======================
# 参数校验异常
# ======================
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    log.warning("参数校验失败 | path=%s | errors=%s", request.url.path, exc.errors())
    return JSONResponse(
        status_code=200,
        content=fail(40000, "参数校验失败",sanitize_errors(exc.errors())).model_dump(),
    )



# ======================
# 业务异常
# ======================
async def biz_exception_handler(request: Request, exc: BizError):
    log.warning("业务异常 | path=%s | code=%s | msg=%s ",request.url.path,exc.code,exc.msg)

    # 拿到完整堆栈
    # tb = traceback.format_exc()
    # log.error("异常堆栈:\n%s", tb)

    return JSONResponse(
        status_code=200,
        content=fail(exc.code, exc.msg).model_dump(),
    )


# ======================
# 系统异常
# ======================
async def exception_handler(request: Request, exc: Exception):
    log.exception("系统异常 | path=%s", request.url.path)
    return JSONResponse(
        status_code=200,
        content=fail(code=ErrorCode.SYSTEM_ERROR,msg="系统异常",).model_dump(),
    )


# ======================
# 注册中心
# ======================
def register_exception_handlers(app: FastAPI):
    # 不用app.add_exception_handler 用 @app.exception_handler(Exception)也可以
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(BizError, biz_exception_handler)
    app.add_exception_handler(Exception, exception_handler)
