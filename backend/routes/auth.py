from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from backend.models.user import User
from backend.database.connection import get_session, engine
from sqlmodel import Session, select
from passlib.hash import bcrypt
import jwt
from backend.core.config import JWT_SECRET

router = APIRouter()

class AuthModel(BaseModel):
    email: str
    password: str

@router.post("/signup")
def signup(auth: AuthModel):
    with Session(engine) as session:
        user = session.exec(select(User).where(User.email==auth.email)).first()
        if user:
            raise HTTPException(status_code=400, detail="Email already exists")
        new_user = User(email=auth.email, password=bcrypt.hash(auth.password))
        session.add(new_user)
        session.commit()
        token = jwt.encode({"user_id": new_user.id}, JWT_SECRET, algorithm="HS256")
        return {"token": token}

@router.post("/login")
def login(auth: AuthModel):
    with Session(engine) as session:
        user = session.exec(select(User).where(User.email==auth.email)).first()
        if not user or not bcrypt.verify(auth.password, user.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        token = jwt.encode({"user_id": user.id}, JWT_SECRET, algorithm="HS256")
        return {"token": token}
