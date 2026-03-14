from pydantic import BaseModel

class TaskSchema(BaseModel):
    title: str
    description: str
    priority: int

    class Config:
        from_attributes = True