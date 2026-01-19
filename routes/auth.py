from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from db.db import get_session
from services.auth_service import AuthService
from schemas.user import UserCreate, UserLogin

router = APIRouter(prefix="/auth", tags=["Auth"])
service = AuthService()

@router.post("/register")
def register(user: UserCreate, session: Session = Depends(get_session)):
    try:
        service.register(session, user.email, user.password)
        return {"message": "Registered"}
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.post("/login")
def login(user: UserLogin, session: Session = Depends(get_session)):
    try:
        return {"access_token": service.login(session, user.email, user.password)}
    except ValueError as e:
        raise HTTPException(401, str(e))
