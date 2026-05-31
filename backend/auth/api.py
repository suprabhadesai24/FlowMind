import os
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..schemas import UserCreate, UserOut, Token
from ..deps import get_db
from . import repository as repo
from . import service as svc

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    existing = repo.get_user_by_username(db, user_in.username) or repo.get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="User with that username or email already exists")
    hashed = svc.hash_password(user_in.password)
    user = repo.create_user(db, user_in, hashed_password=hashed)
    return user

@router.post("/login", response_model=Token)
def login(form_data: UserCreate, db: Session = Depends(get_db)):
    # Accept username or email in 'username' field for simplicity
    user = repo.get_user_by_username(db, form_data.username) or repo.get_user_by_email(db, form_data.username)
    if not user or not svc.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access_token = svc.create_access_token(subject=user.username, expires_delta=timedelta(minutes=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15"))))
    return {"access_token": access_token, "token_type": "bearer", "expires_in": int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")) * 60}

from fastapi import Header

def get_current_user(authorization: str = Header(None), db: Session = Depends(get_db)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid auth scheme")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authorization header")
    try:
        data = svc.decode_token(token)
        username = data.get("sub")
        if not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = repo.get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

@router.get("/me", response_model=UserOut)
def me(current_user = Depends(get_current_user)):
    return current_user