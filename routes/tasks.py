from fastapi import FastAPI, APIRouter
from schemas.Task import Task

tasks_router = APIRouter(prefix="/tasks", tags=["tasks"])

@tasks_router.post("/create")
async def create_task(task: Task):
    return {"message": "Task created successfully", "priority": task.priority}

