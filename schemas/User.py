import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator

from schemas.Project import Project
from schemas.Task import Task


class User(BaseModel):
    id: int
    name: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str
    password_confirm: str
    active_projects: list[Project]

    @field_validator("password_confirm")
    def passwords_match(cls, password2, values):
        if password2 != values.data.get("password"):
            raise ValueError("Passwords do not match")
        return password2

user = User(
    id=1,
    name="John Doe",
    email="example@mail.com",
    password="securepassword!",
    password_confirm="securepassword!",
    active_projects=[
        Project(
            id=1,
            name="Project Alpha",
            tasks=[
                Task(
                    id=1,
                    title="Complete project",
                    description="Finish the project by the end of the year",
                    priority="high",
                    deadline=datetime.datetime(2026, 12, 31, 23, 59, 59)
                )
            ],
            created_by="example@mail.com"
        )
    ]
)
print(user)