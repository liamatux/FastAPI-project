import datetime

from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, DateTime
from database import Base

class TASK(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    priority = Column(String, index=True)
    deadline = Column(DateTime, index=True)
    created_at = Column(DateTime, default= datetime.datetime.now(), index=True)
    is_finished = Column(Boolean, default=False)
#   owner_id = Column(Integer, ForeignKey("users.id"))
#   project_id = Column(Integer, ForeignKey("projects.id"))

