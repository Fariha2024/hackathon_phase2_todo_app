from fastapi import APIRouter, HTTPException, Header, Depends
from backend.models.task import Task
from backend.models.user import User
from backend.database.connection import Session, engine
from sqlmodel import select
import jwt
from backend.core.config import JWT_SECRET

router = APIRouter()

def get_current_user(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid auth")
    token = authorization.split(" ")[1]
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return payload["user_id"]
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/")
def list_tasks(user_id: str = Depends(get_current_user)):
    with Session(engine) as session:
        tasks = session.exec(select(Task).where(Task.user_id == user_id)).all()
        return tasks

# Implement create_task, update_task, delete_task, toggle_completion similarly
