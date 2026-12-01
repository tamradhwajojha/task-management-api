from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.schemas import JobAccepted, JobPublic, UserPublic
from app.store import create_job, finish_job, get_job

router = APIRouter(prefix="/api/v1/jobs", tags=["background jobs"])


def process_job(job_id: str) -> None:
    """Replace this quick demo with slow work handled by a durable worker."""
    finish_job(job_id)


@router.post(
    "",
    response_model=JobAccepted,
    status_code=status.HTTP_202_ACCEPTED,
)
def enqueue_demo_job(
    background_tasks: BackgroundTasks,
    current_user: UserPublic = Depends(get_current_user),
) -> JobAccepted:
    job = create_job(current_user.id)
    background_tasks.add_task(process_job, job.id)
    return job


@router.get("/{job_id}", response_model=JobPublic)
def read_job(
    job_id: str,
    current_user: UserPublic = Depends(get_current_user),
) -> JobPublic:
    job = get_job(job_id, current_user.id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
