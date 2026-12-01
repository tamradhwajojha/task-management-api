from datetime import datetime, timezone
from threading import RLock
from typing import Dict, List, Optional
from uuid import uuid4

from app.core.security import hash_password
from app.schemas import JobPublic, TaskCreate, TaskPublic, TaskUpdate, UserPublic

_lock = RLock()
_users_by_email: Dict[str, dict] = {}
_users_by_id: Dict[str, dict] = {}
_tasks: Dict[str, TaskPublic] = {}
_jobs: Dict[str, JobPublic] = {}
_job_owners: Dict[str, str] = {}


def create_user(email: str, password: str) -> Optional[UserPublic]:
    normalized_email = email.lower()
    with _lock:
        if normalized_email in _users_by_email:
            return None
        user = {
            "id": str(uuid4()),
            "email": normalized_email,
            "hashed_password": hash_password(password),
        }
        _users_by_email[normalized_email] = user
        _users_by_id[user["id"]] = user
        return UserPublic(id=user["id"], email=user["email"])


def get_user_by_email(email: str) -> Optional[dict]:
    with _lock:
        return _users_by_email.get(email.lower())


def get_user_by_id(user_id: str) -> Optional[UserPublic]:
    with _lock:
        user = _users_by_id.get(user_id)
        if user is None:
            return None
        return UserPublic(id=user["id"], email=user["email"])


def create_task(data: TaskCreate, owner_id: str) -> TaskPublic:
    task = TaskPublic(
        id=str(uuid4()),
        title=data.title,
        description=data.description,
        completed=False,
        owner_id=owner_id,
        created_at=datetime.now(timezone.utc),
    )
    with _lock:
        _tasks[task.id] = task
    return task


def list_tasks(owner_id: str) -> List[TaskPublic]:
    with _lock:
        return [task for task in _tasks.values() if task.owner_id == owner_id]


def get_task(task_id: str, owner_id: str) -> Optional[TaskPublic]:
    with _lock:
        task = _tasks.get(task_id)
        if task is None or task.owner_id != owner_id:
            return None
        return task


def update_task(
    task_id: str, owner_id: str, changes: TaskUpdate
) -> Optional[TaskPublic]:
    with _lock:
        task = _tasks.get(task_id)
        if task is None or task.owner_id != owner_id:
            return None
        updated = task.model_copy(update=changes.model_dump(exclude_unset=True))
        _tasks[task_id] = updated
        return updated


def delete_task(task_id: str, owner_id: str) -> bool:
    with _lock:
        task = _tasks.get(task_id)
        if task is None or task.owner_id != owner_id:
            return False
        del _tasks[task_id]
        return True


def create_job(owner_id: str) -> JobPublic:
    job = JobPublic(id=str(uuid4()), status="queued")
    with _lock:
        _jobs[job.id] = job
        _job_owners[job.id] = owner_id
    return job


def finish_job(job_id: str) -> None:
    with _lock:
        job = _jobs.get(job_id)
        if job is not None:
            _jobs[job_id] = job.model_copy(
                update={"status": "completed", "result": "Background work finished"}
            )


def get_job(job_id: str, owner_id: str) -> Optional[JobPublic]:
    with _lock:
        if _job_owners.get(job_id) != owner_id:
            return None
        return _jobs.get(job_id)
