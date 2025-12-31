from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional

class TaskStatusEnum(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    done = "done"

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatusEnum = TaskStatusEnum.pending

class TaskUpdate(TaskCreate):
    pass

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: TaskStatusEnum
    created_at: datetime

    class Config:
        from_attributes = True
