from fastapi import APIRouter, HTTPException
from task.task_schemas import TaskSchema
from storage import create_task, get_task, update_task, toggle_complete, delete_task, list_tasks

task_router = APIRouter(prefix="/task", tags=["task"])

@task_router.post("/create")
async def create_task_route(task_data: TaskSchema):
    task = create_task(task_data.title, task_data.description, task_data.priority)
    return {"message": "Task created successfully", "task_id": task.id}

@task_router.post("/update/{task_id}")
async def update_task_route(task_id: int, task_data: TaskSchema):
    task = update_task(task_id, title=task_data.title, description=task_data.description, priority=task_data.priority)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task updated successfully"}

@task_router.post("/complete/{task_id}")
async def complete_task_route(task_id: int):
    task = toggle_complete(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task marked as completed"}

@task_router.post("/delete/{task_id}")
async def delete_task_route(task_id: int):
    ok = delete_task(task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}

@task_router.get("/list")
async def list_tasks_route():
    tasks = list_tasks()
    return tasks