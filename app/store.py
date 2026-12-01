from typing import List, Optional

from app.schemas import JobPublic, TaskCreate, TaskPublic, TaskUpdate, UserPublic

# These dictionaries are temporary learning storage. Later milestones replace selected
# parts with Redis, a message broker, and a database.
_users_by_email = {}
_users_by_id = {}
_tasks = {}
_jobs = {}
_job_owners = {}


def create_user(email: str, password: str) -> Optional[UserPublic]:
    # TASK M1.5: Normalize email, reject duplicates, hash the password, and store the user.
    raise NotImplementedError("Complete M1.5: create user in the learning store")


def get_user_by_email(email: str) -> Optional[dict]:
    # TASK M1.6: Find a stored user by normalized email for login.
    raise NotImplementedError("Complete M1.6: find user by email")


def get_user_by_id(user_id: str) -> Optional[UserPublic]:
    # TASK M1.7: Find a user by ID and return only public fields.
    raise NotImplementedError("Complete M1.7: find public user by ID")


def create_task(data: TaskCreate, owner_id: str) -> TaskPublic:
    # TASK M2.1: Create a task with a unique ID, owner, default completion state, and timestamp.
    raise NotImplementedError("Complete M2.1: create task")


def list_tasks(owner_id: str) -> List[TaskPublic]:
    # TASK M2.2: Return only tasks owned by owner_id.
    raise NotImplementedError("Complete M2.2: list tasks for one owner")


def get_task(task_id: str, owner_id: str) -> Optional[TaskPublic]:
    # TASK M2.3: Return the task only when it belongs to owner_id.
    raise NotImplementedError("Complete M2.3: get an owned task")


def update_task(
    task_id: str, owner_id: str, changes: TaskUpdate
) -> Optional[TaskPublic]:
    # TASK M2.4: Apply only supplied fields and enforce ownership.
    raise NotImplementedError("Complete M2.4: update an owned task")


def delete_task(task_id: str, owner_id: str) -> bool:
    # TASK M2.5: Delete only an owned task; return whether deletion happened.
    raise NotImplementedError("Complete M2.5: delete an owned task")


def create_job(owner_id: str) -> JobPublic:
    # TASK M8.1: Keep the simple demo job owner-scoped before replacing it with a broker.
    raise NotImplementedError("Complete M8.1: create a demo job")


def finish_job(job_id: str) -> None:
    # TASK M8.2: Update a stored demo job when its background callback completes.
    raise NotImplementedError("Complete M8.2: finish a demo job")


def get_job(job_id: str, owner_id: str) -> Optional[JobPublic]:
    # TASK M8.3: Return job status only to its owner.
    raise NotImplementedError("Complete M8.3: get an owned job")
