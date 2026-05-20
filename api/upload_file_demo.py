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