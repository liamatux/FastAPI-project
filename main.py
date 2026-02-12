from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy.sql.annotation import Annotated

from routes.tasks import tasks_router
from routes.projects import projects_router
from database import engine, SessionLocal, Base
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(tasks_router)
app.include_router(projects_router)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@app.get("/")
async def root():
    return {"message": "Hello Mario!"}


