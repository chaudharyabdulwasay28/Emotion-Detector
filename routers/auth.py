from schemas import UserSignup

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session
from database import SessionLocal, User

import bcrypt
import jwt

from datetime import datetime, timedelta

router = APIRouter()

SECRET_KEY = "emotion_secret_key"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/signup")
def signup(
    user: UserSignup,
    db: Session = Depends(get_db)
):

    hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"),
        bcrypt.gensalt()
    )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password.decode("utf-8")
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully"
    }


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user_record = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user_record:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not bcrypt.checkpw(
        form_data.password.encode("utf-8"),
        user_record.hashed_password.encode("utf-8")
    ):
        raise HTTPException(
            status_code=401,
            detail="Wrong password"
        )

    token = jwt.encode(
        {
            "user_id": user_record.id,
            "exp": datetime.utcnow() + timedelta(hours=2)
        },
        SECRET_KEY,
        algorithm="HS256"
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }