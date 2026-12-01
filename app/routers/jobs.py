from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.schemas import JobAccepted, JobPublic, UserPublic

router = APIRouter(prefix="/api/v1/jobs", tags=["background jobs"])


def process_job(job_id: str) -> None:
    # TASK M8.1: Implement a small demo callback. Later move durable work to a worker.
    raise NotImplementedError("Complete M8.1: demo job callback")


@router.post("", response_model=JobAccepted, status_code=status.HTTP_202_ACCEPTED)
def enqueue_demo_job(
    background_tasks: BackgroundTasks,
    current_user: UserPublic = Depends(get_current_user),
) -> JobAccepted:
    # TASK M8.2: Create an owned job, schedule process_job, and return 202 plus job ID.
    raise HTTPException(status_code=501, detail="Complete M8.2: enqueue a demo job")


@router.get("/{job_id}", response_model=JobPublic)
def read_job(
    job_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> JobPublic:
    # TASK M8.3: Return status only to the job owner; otherwise return 404.
    raise HTTPException(status_code=501, detail="Complete M8.3: read demo job")
