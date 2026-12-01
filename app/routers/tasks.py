from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.core.dependencies import get_current_user
from app.schemas import TaskCreate, TaskPage, TaskPublic, TaskUpdate, UserPublic

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])


@router.post("", response_model=TaskPublic, status_code=status.HTTP_201_CREATED)
def add_task(
    payload: TaskCreate,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    # TASK M2.6: Create an owned task and return it with HTTP 201.
    # TASK M4.6: Invalidate this owner's cached task pages after creating it.
    # TASK M6.8: After storing it, publish a task-created event for this owner.
    raise HTTPException(status_code=501, detail="Complete M2.6: create task route")


@router.get("", response_model=TaskPage)
def read_tasks(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPage:
    # TASK M3.1: List only this user's tasks; calculate total before slicing by limit/offset.
    # TASK M4.5: Cache the page with a key containing owner, limit, offset, and filters.
    raise HTTPException(status_code=501, detail="Complete M3.1: paginated task list")


@router.get("/{task_id}", response_model=TaskPublic)
def read_task(
    task_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    # TASK M2.7: Return one owned task or 404 when missing/not owned.
    raise HTTPException(status_code=501, detail="Complete M2.7: get task route")


@router.patch("/{task_id}", response_model=TaskPublic)
def edit_task(
    task_id: str,
    payload: TaskUpdate,
    current_user: UserPublic = Depends(get_current_user),
) -> TaskPublic:
    # TASK M2.8: Reject an empty patch, update only supplied fields, and return 404 if unavailable.
    # TASK M4.6: Invalidate this owner's cached task pages after a successful update.
    raise HTTPException(status_code=501, detail="Complete M2.8: update task route")


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_task(
    task_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> Response:
    # TASK M2.9: Delete an owned task; return 404 if it does not exist for this user.
    # TASK M4.6: Invalidate this owner's cached task pages after a successful delete.
    raise HTTPException(status_code=501, detail="Complete M2.9: delete task route")
