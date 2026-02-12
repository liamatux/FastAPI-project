from fastapi import FastAPI
from routes.tasks import tasks_router
from routes.projects import projects_router

app = FastAPI()

app.include_router(tasks_router)
app.include_router(projects_router)

@app.get("/")
async def root():
    return {"message": "Hello Mario!"}


