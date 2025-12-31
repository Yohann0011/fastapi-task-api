from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from sqlalchemy.sql import func
from app.db.base import Base
import enum

class TaskStatus(str, enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    done = "done"

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    # 👇 Agrega `checkfirst=True` aquí:
    status = Column(Enum(TaskStatus, name="taskstatus", create_type=True, checkfirst=True), default=TaskStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())