from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from uuid import uuid4
from backend.models.user import User

class Task(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    title: str
    description: Optional[str] = None
    completed: bool = False
