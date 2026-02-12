import datetime

from pydantic import BaseModel, EmailStr, Field

from schemas.Task import Task


class Project(BaseModel):
    id: int
    name: str = Field(min_length=3, max_length=50)
    tasks: list[Task]
    created_by: EmailStr
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.now)

deadline = datetime.datetime(2026, 12, 31, 23, 59, 59)
task = Task(id=1, title="Complete project", description="Finish the project by the end of the year", priority="high", deadline=deadline)
task2 = Task(id=2, title="Review project", description="Review the project progress", priority="medium", deadline=deadline)
tasks = [task, task2]
project = Project(id=1, name="Project Alpha", tasks=tasks, created_by="example@mail.com")
