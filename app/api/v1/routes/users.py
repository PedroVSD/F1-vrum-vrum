from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate, UserRead
from app.services.user_service import create_user, list_users

router = APIRouter()


@router.get("", response_model=list[UserRead])
def get_users():
    return list_users()


@router.post("", response_model=UserRead, status_code=201)
def post_user(payload: UserCreate):
    try:
        return create_user(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
