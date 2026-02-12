
from fastapi import FastAPI, APIRouter
from schemas.Project import Project

projects_router = APIRouter(prefix="/projects", tags=["projects"])

@projects_router.post("/create")
async def create_task(project: Project):
    if len(project.tasks) == 0:
        return {"message": "Project cannot have more than 10 tasks"}
    return {"message": "Project created successfully", "project_name": project.name}