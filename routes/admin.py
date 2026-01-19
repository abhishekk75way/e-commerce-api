from core.dependencies import admin_required
from fastapi import APIRouter, Depends
from sqlmodel import Session
from db.db import get_session
from models.user import User
from core.security import hash_password

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/add-admin")
def add_admin(
    email: str,
    password: str,
    session: Session = Depends(get_session),
    _ = Depends(admin_required)
):
    admin = User(
        email=email,
        password=hash_password(password),
        role="admin"
    )
    session.add(admin)
    session.commit()
    session.refresh(admin)
    return {"message": "Admin created successfully"}

@router.get("/users")
def list_users(admin: User = Depends(admin_required)):
    return {"message": "Only admins can see this"}
