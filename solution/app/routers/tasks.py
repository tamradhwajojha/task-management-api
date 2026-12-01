from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.core.dependencies import get_current_user
from app.schemas import TaskCreate, TaskPage, TaskPublic, TaskUpdate, UserPublic
from app.services.cache import task_cache
from app.services.events import event_bus
from app.store import create_task, delete_task, get_task, list_tasks, update_task

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])
CACHE_TTL_SECONDS = 15


@router.post(
    "",
    response_model=TaskPublic,
    status_code=status.HTTP_201_CREATED,
)
async def add_task(
    payload: TaskCreate,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    task = create_task(payload, current_user.id)
    task_cache.clear_prefix("tasks:{}:".format(current_user.id))
    await event_bus.publish(
        current_user.id,
        {"type": "task.created", "task": task.model_dump(mode="json")},
    )
    return task


@router.get("", response_model=TaskPage)
def read_tasks(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPage:
    cache_key = "tasks:{}:{}:{}".format(current_user.id, limit, offset)
    cached_page = task_cache.get(cache_key)
    if cached_page is not None:
        return cached_page

    tasks = list_tasks(current_user.id)
    page = TaskPage(
        items=tasks[offset : offset + limit],
        total=len(tasks),
        limit=limit,
        offset=offset,
    )
    task_cache.set(cache_key, page, CACHE_TTL_SECONDS)
    return page


@router.get("/{task_id}", response_model=TaskPublic)
def read_task(
    task_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    task = get_task(task_id, current_user.id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=TaskPublic)
def edit_task(
    task_id: str,
    payload: TaskUpdate,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    if not payload.model_fields_set:
        raise HTTPException(status_code=422, detail="Provide at least one field")
    task = update_task(task_id, current_user.id, payload)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    task_cache.clear_prefix("tasks:{}:".format(current_user.id))
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_task(
    task_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> Response:
    if not delete_task(task_id, current_user.id):
        raise HTTPException(status_code=404, detail="Task not found")
    task_cache.clear_prefix("tasks:{}:".format(current_user.id))
    return Response(status_code=status.HTTP_204_NO_CONTENT)
