import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field, field_validator

class Task(BaseModel):
    id: Optional[int] = None
    title: str = Field(min_length=5, max_length=100)
    description: Optional[str] = "no description"
    priority: Literal["low", "medium", "high"]
    deadline: datetime.datetime
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.now)
    is_finished: bool = False

    @field_validator("deadline")
    def deadline_must_be_future(cls, deadline):
        if deadline.replace(tzinfo = datetime.timezone.utc) <= datetime.datetime.now(datetime.timezone.utc):
            raise ValueError("Deadline must be in the future")
        return deadline

