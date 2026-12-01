from fastapi import FastAPI

from app.routers import auth, jobs, realtime, tasks, webhooks

app = FastAPI(
    title="FastAPI Hands-on Lab",
    description="A learning-first API for practicing FastAPI and backend systems.",
    version="0.1.0",
)

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(realtime.router)
app.include_router(jobs.router)
app.include_router(webhooks.router)


@app.get("/health", tags=["operations"])
def health_check() -> dict:
    return {"status": "healthy"}
