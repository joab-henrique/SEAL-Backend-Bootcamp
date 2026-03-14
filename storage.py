import json
from pathlib import Path
from threading import Lock
from typing import List, Optional, Dict, Any
from datetime import datetime
from models import Task, get_brasilia_time

BASE_DIR = Path(__file__).parent
DB_FILE = BASE_DIR / "data.json"
_lock = Lock()

def _read_db() -> Dict[str, Any]:
    if not DB_FILE.exists():
        return {"tasks": [], "counters": {"task": 0}}
    with DB_FILE.open("r", encoding="utf-8") as f:
        data = json.load(f)
        if "tasks" not in data:
            data["tasks"] = []
        if "counters" not in data:
            data["counters"] = {"task": 0}
        if "task" not in data["counters"]:
            data["counters"]["task"] = 0
        return data

def _write_db(data: Dict[str, Any]):
    with _lock:
        with DB_FILE.open("w", encoding="utf-8") as f:
            json.dump(data, f, default=str, indent=2, ensure_ascii=False)

def create_task(title: str, description: str, priority: int) -> Task:
    data = _read_db()
    data["counters"]["task"] += 1
    tid = data["counters"]["task"]
    created_at = get_brasilia_time().isoformat()
    task = {
        "id": tid,
        "title": title,
        "description": description,
        "priority": priority,
        "is_completed": False,
        "created_at": created_at,
    }
    data["tasks"].append(task)
    _write_db(data)
    return Task(**task)

def get_task(task_id: int) -> Optional[Task]:
    data = _read_db()
    for t in data["tasks"]:
        if t["id"] == task_id:
            return Task(**t)
    return None

def update_task(task_id: int, **fields) -> Optional[Task]:
    data = _read_db()
    for t in data["tasks"]:
        if t["id"] == task_id:
            for k, v in fields.items():
                if k in t:
                    t[k] = v
            _write_db(data)
            return Task(**t)
    return None

def toggle_complete(task_id: int) -> Optional[Task]:
    data = _read_db()
    for t in data["tasks"]:
        if t["id"] == task_id:
            t["is_completed"] = not t.get("is_completed", False)
            _write_db(data)
            return Task(**t)
    return None

def delete_task(task_id: int) -> bool:
    data = _read_db()
    for i, t in enumerate(data["tasks"]):
        if t["id"] == task_id:
            data["tasks"].pop(i)
            _write_db(data)
            return True
    return False

def list_tasks() -> List[Task]:
    data = _read_db()
    tasks = [Task(**t) for t in data["tasks"]]
    tasks.sort(key=lambda x: x.created_at or "", reverse=True)
    return tasks
