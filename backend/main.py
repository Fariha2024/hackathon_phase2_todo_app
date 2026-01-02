from fastapi import FastAPI

app = FastAPI(title="Hackathon Todo App - Phase II")

# Import routes (to be implemented later)
from backend.routes import tasks, auth  # noqa

app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

@app.get("/")
def root():
    return {"message": "Todo App Backend Running"}
