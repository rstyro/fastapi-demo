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


@router.get("/users/{user_id}")
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="用户不存在")
    return ok(db_user)


@router.post("/users/{user_id}/items/")
def create_item_for_user(
        user_id: int,
        item: schemas.ItemCreate,
        db: Session = Depends(get_db),
):
    return ok(crud.create_item(db=db, item=item, user_id=user_id))


@router.get("/items/")
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = crud.get_items(db, skip=skip, limit=limit)
    return ok(items)