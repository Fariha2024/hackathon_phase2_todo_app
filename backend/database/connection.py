
from sqlmodel import SQLModel, create_engine, Session
from backend.core.config import DATABASE_URL

# Create engine
engine = create_engine(DATABASE_URL, echo=True)

# Function to initialize DB tables
def init_db():
    from backend.models.user import User
    from backend.models.task import Task
    SQLModel.metadata.create_all(engine)

# Helper to get a DB session
def get_session():
    with Session(engine) as session:
        yield session
