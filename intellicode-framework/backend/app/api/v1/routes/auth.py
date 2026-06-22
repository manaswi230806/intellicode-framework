"""Authentication routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.schemas import UserRegister, UserLogin, TokenResponse, UserOut, MessageResponse
from app.controllers.auth_controller import AuthController

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=201)
def register(payload: UserRegister, db: Session = Depends(get_db)):
    return AuthController.register(db, payload)


@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    return AuthController.login(db, payload)


@router.get("/me", response_model=UserOut)
def me(current_user=Depends(lambda: None)):
    from app.core.security import get_current_user
    return current_user


@router.post("/logout", response_model=MessageResponse)
def logout():
    return {"message": "Logged out successfully"}
