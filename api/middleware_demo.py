from fastapi import APIRouter, Request
from base.response import ok
import logging
import time
import json

router = APIRouter()

logger = logging.getLogger(__name__)


async def log_middleware(request: Request, call_next):
    start_time = time.time()
    
    body = None
    content_type = request.headers.get("content-type", "")
    
    if content_type and "application/json" in content_type.lower():
        body_bytes = await request.body()
        if body_bytes:
            try:
                body = json.loads(body_bytes)
            except json.JSONDecodeError:
                body = body_bytes
    
    log_message = (
        f"Request started | Method: {request.method} | Path: {request.url.path} | "
        f"Query: {request.query_params} | Client: {request.client.host}"
    )
    if body is not None:
        log_message += f" | Body: {json.dumps(body) if isinstance(body, dict) else body.decode('utf-8') if isinstance(body, bytes) else str(body)}"
    
    logger.info(log_message)
    
    try:
        response = await call_next(request)
        process_time = time.time() - start_time
        
        logger.info(
            f"Request completed | Method: {request.method} | Path: {request.url.path} | "
            f"Status: {response.status_code} | Duration: {process_time:.4f}s"
        )
        
        return response
    except Exception as e:
        process_time = time.time() - start_time
        logger.error(
            f"Request failed | Method: {request.method} | Path: {request.url.path} | "
            f"Error: {str(e)} | Duration: {process_time:.4f}s"
        )
        raise


@router.get("/test")
async def test_middleware():
    return ok({"message": "Middleware log test success"})


@router.get("/delay/{seconds}")
async def test_delay(seconds: int):
    import asyncio
    await asyncio.sleep(seconds)
    return ok({"message": f"Delayed response after {seconds} seconds"})


@router.post("/echo")
async def echo_body(request: Request):
    body_bytes = await request.body()
    body = json.loads(body_bytes) if body_bytes else {}
    return ok({"received": body})