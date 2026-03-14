from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timedelta, timezone


BRASILIA_TZ = timezone(timedelta(hours=-3))
def get_brasilia_time():
    return datetime.now(BRASILIA_TZ)


class Task(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    is_completed: bool = False
    created_at: Optional[datetime]

    class Config:
        orm_mode = True
