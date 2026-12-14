from fastapi import APIRouter, Depends, Header
from core.database import get_db
from services.auth_service import register, current_user
from schemas.user_schema import Registration

router = APIRouter()


@router.post("/register", status_code=201)
def signup(data: Registration, x_admin_key: str | None = Header(None), db=Depends(get_db)):
    return register(db, data, x_admin_key)


@router.get("/me")
def profile(user=Depends(current_user)):
    return {"username": user.username, "role": user.role}
