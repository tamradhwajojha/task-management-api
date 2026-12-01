# FastAPI Hands-on Lab

A learning-first FastAPI project. The root `app/` is intentionally incomplete practice code: it has a small working base and clear `TASK Mx.y` comments where you implement features. `solution/` contains the complete reference implementation.

> **Learning project, not production software.** Users, tasks, rate-limit counters, cache entries, event subscribers, and job statuses live in process memory. They disappear on restart and are not shared across multiple server processes. The local JWT key is only for development. Do not deploy this project as-is.

## Start learning here

**Your order:** Read this README first, then read [Milestone.md](./Milestone.md) and start with M1, then open the root `app/` files listed in that milestone and follow their `TASK Mx.y` comments. Implement and test there. Use [`solution/`](./solution/) only as a reference when stuck; do not copy it over your practice files.

## What you will practice

- FastAPI routes, dependency injection, Pydantic validation, and OpenAPI docs
- Password hashing, bearer tokens, authentication, and per-user authorization
- Pagination, caching, and rate limiting
- WebSockets, Server-Sent Events (SSE), and signed inbound webhooks
- Background tasks, then durable workers and message brokers
- Testing APIs and making informed infrastructure choices

## Quick start

You need Python 3.9 or newer. Docker is optional; the core API and tests run without it.

```bash
# From the repository root
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
```

For anything beyond local learning, replace the example secrets. Generate values with `python -c "import secrets; print(secrets.token_urlsafe(48))"` and put the results in `.env` as `JWT_SECRET` and `WEBHOOK_SECRET`. Do not commit `.env`.

Run the API. The health endpoint and docs are available immediately; feature endpoints intentionally return `501 Not Implemented` until you complete their milestones:

```bash
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for interactive Swagger docs, [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) for ReDoc, and [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) for a health check. Stop the server with Ctrl+C.

Run the tests in a second terminal with the virtual environment activated:

```bash
python -m unittest discover -s tests -v
```

## Your first learning session

1. Start the server and open `/docs` and `/health`. The health route should return `{"status":"healthy"}`.
2. Read M1 in [Milestone.md](./Milestone.md).
3. Open only the M1 files named there. In each file, search for comments beginning `TASK M1.` and implement them in order.
4. Add the tests requested by M1. Remove the M1 test's `unittest.skip` only when you are ready to run it.
5. Run `python -m unittest discover -s tests -v`. The initial smoke test passes; unfinished milestone exercises are skipped.
6. If blocked, compare the matching file in `solution/`, then return to the root file and write the implementation yourself.

## Repository map: where to write what

```text
app/
  main.py                  Create the FastAPI app and register routers
  schemas.py               Request/response models and validation rules
  store.py                 Learning storage functions with task-by-task TODO comments
  core/
    config.py              Environment-backed settings
    security.py            M1 TODOs: password hashing and JWT creation/verification
    dependencies.py        M1 TODO: authenticated-user dependency
  routers/
    auth.py                M1 TODOs: registration, login, and current-user route
    tasks.py               M2-M4 TODOs: CRUD, pagination, and cache use
    realtime.py            M6 TODOs: WebSocket and SSE
    jobs.py                M8 TODOs: background-task example
    webhooks.py            M7 TODO: signed webhook receiver
  services/
    cache.py               M4 TODO: TTL cache (then Redis extension)
    events.py              M6 TODO: in-process event broadcast for SSE
    rate_limit.py          M5 TODO: sliding-window rate limiter
tests/
  test_api.py              Smoke test and skipped milestone test starting points
compose.yaml               Optional Redis, RabbitMQ, Kafka, and SQS lab services
solution/                  Standalone reference implementation
Milestone.md               File-by-file learning tasks, M1 through M10
```

Keep HTTP parsing and response behavior in `routers/`; put request/response shapes in `schemas.py`; put reusable business or infrastructure behavior in `services/`. Add focused tests as each milestone asks. Do not put credentials in source code—use `.env` and add new variable names to `.env.example` with safe local-only examples.

## Learning principles

- Implement one TODO at a time; don't paste the whole solution into the learning app.
- Read the function signature and adjacent comments before coding.
- Add a test for each behavior and run it before moving to the next task.
- Keep secrets out of source, and treat all in-memory services as local-only examples.
- For Redis and brokers, choose one extension at a time. The exact tasks are in M4, M5, M6, and M9 of `Milestone.md`.

## Optional infrastructure

`compose.yaml` is only for the corresponding labs; it is not required for the core API. Start one service profile at a time:

```bash
docker compose --profile redis up -d
docker compose --profile rabbitmq up -d
docker compose --profile kafka up -d
docker compose --profile sqs up -d
docker compose down
```

`docker compose down` stops and removes the lab containers. The sample compose setup is for local development only; do not expose its ports or default credentials publicly.

## Troubleshooting

- **Feature endpoint returns `501 Not Implemented`**: expected until you complete that endpoint's milestone and replace its starter response.
- **`JWT_SECRET must be set`**: copy `.env.example` to `.env`, then restart Uvicorn.
- **`Address already in use`**: stop the other server or choose another port, e.g. `uvicorn app.main:app --reload --port 8001`.
- **`401 Unauthorized`**: register, log in, and send `Authorization: Bearer <access_token>`.
- **Data disappears after restart**: expected—the starter store is in memory. Persist it as a database in the production-shaped lab.
- **Docker command fails**: Docker Desktop/Engine must be installed and running; the core API does not depend on Docker.

## Reference implementation

The [`solution/`](./solution/) folder is a standalone copy of the complete working implementation. To run it, follow [solution/README.md](./solution/README.md). Keep your practice changes in the root project.
