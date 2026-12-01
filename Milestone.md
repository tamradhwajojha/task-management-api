# FastAPI Hands-on Milestones

This file is the work plan. Follow the milestones in order. The root `app/` is your **learning workspace**: it contains starter code, a working health endpoint, and `TASK Mx.y` comments explaining what to implement. The [`solution/`](./solution/) directory is the **complete reference answer**. Do not copy it over your learning files.

## The learning loop

1. Read the root [README.md](./README.md) first for setup and the project map.
2. Read one milestone here. Start with **M1 — Authentication**.
3. Open only the files named by that milestone in the root `app/` or `tests/`.
4. Find the matching `TASK Mx.y` comments and implement them in order.
5. Run the tests and manual checks listed for that milestone.
6. If stuck, inspect the matching files under `solution/app/` or `solution/tests/`, understand the idea, close the reference, and implement it in the root files yourself.
7. Leave `solution/` unchanged. The two trees are intentionally different: root is incomplete practice code; solution is complete reference code.

The root test suite initially runs a health-check smoke test and skips the milestone exercises. Remove a skip only when you are ready to run that exercise. Later milestones add work that depends on earlier milestones, so the complete application is not expected to work on day one.

```bash
# From the repository root, with the virtual environment active
python -m unittest discover -s tests -v
```

## Project map

| File/folder | What it is for |
|---|---|
| `app/main.py` | Creates the FastAPI app, includes routers, and serves `/health` |
| `app/schemas.py` | Pydantic request/response models |
| `app/store.py` | Temporary in-memory users, tasks, and job storage |
| `app/core/config.py` | Environment configuration; starter configuration is supplied |
| `app/core/security.py` | Password hashing and JWT operations — M1 |
| `app/core/dependencies.py` | Resolves the authenticated user — M1 |
| `app/routers/auth.py` | Registration, login, and `/me` — M1 |
| `app/routers/tasks.py` | Task CRUD — M2; pagination — M3; cache integration — M4 |
| `app/services/cache.py` | TTL cache, then Redis extension — M4 |
| `app/services/rate_limit.py` | Authentication rate limiter — M5 |
| `app/routers/realtime.py`, `app/services/events.py` | WebSocket and SSE — M6 |
| `app/routers/webhooks.py` | Signed webhook receiver — M7 |
| `app/routers/jobs.py`, `app/store.py` | Background job example — M8 |
| `workers/`, `app/services/` | Add a broker producer/worker for M9 |
| `tests/test_api.py` | Smoke test and milestone tests you add as you learn |
| `solution/` | Full answer key; inspect only when stuck |

---

## M1 — Authentication and authorization

**Goal:** Register a user, hash their password, issue and verify a signed access token, and resolve the token to the correct user.

**Read first:** `app/schemas.py`, `app/core/config.py`, `app/core/security.py`, `app/core/dependencies.py`, `app/store.py`, `app/routers/auth.py`.

### Tasks

1. **Understand the supplied models and settings.** `RegisterRequest` and `LoginRequest` validate email/password input. `JWT_SECRET` and token lifetime come from `app/core/config.py`. Never hard-code a real secret.
2. **`TASK M1.1` — Hash passwords.** In `app/core/security.py`, implement `hash_password` with the supplied password-hash object. The stored value must be a hash and must not reveal the original password.
3. **`TASK M1.2` — Verify passwords.** Implement `verify_password(plain_password, hashed_password)` and return `True` only for the matching password.
4. **`TASK M1.3` — Create access tokens.** Implement `create_access_token(user_id)`. Include the user ID in the JWT `sub` claim, include an expiration, and sign using `JWT_SECRET` and the fixed `ALGORITHM`.
5. **`TASK M1.4` — Verify access tokens.** Implement `verify_access_token(token)`. Decode with an explicit allowed algorithm. Return claims for a valid, unexpired token and `None` for an invalid or expired token.
6. **`TASK M1.5–M1.7` — Create and find users.** In `app/store.py`, implement `create_user`, `get_user_by_email`, and `get_user_by_id`. Normalize email consistently, reject duplicates, store only the password hash, and return `UserPublic` rather than private storage fields.
7. **`TASK M1.8–M1.9` — Register and log in.** In `app/routers/auth.py`, implement `/register` and `/token`. Use `201` for registration, `409` for duplicate email, and the same `401` response for unknown email and wrong password.
8. **`TASK M1.10` — Resolve the current user.** In `app/core/dependencies.py`, implement `get_current_user`. Missing/invalid/expired tokens and unknown subjects must return `401` with `WWW-Authenticate: Bearer`.
9. **`TASK M1.11` — Finish `/me`.** In `app/routers/auth.py`, return the `UserPublic` supplied by the dependency.
10. **`TASK M1.12` — Test your work.** In `tests/test_api.py`, remove the M1 skip and test registration, login, `/me`, duplicate registration, wrong password, missing token, invalid token, and expired token. Add an assertion proving that the stored password is not the plain-text password.

**Where the file tells you what to do:** look for `TASK M1.1` through `TASK M1.12` in the listed files. The comment immediately above each starter function describes its expected behavior.

**Acceptance check:** A user can register and log in; only a valid token can read `/me`; a password hash, never a password, is stored or returned.

**Reference when stuck:** `solution/app/core/security.py`, `solution/app/core/dependencies.py`, `solution/app/store.py`, `solution/app/routers/auth.py`, and `solution/tests/test_api.py`.

---

## M2 — Task schemas and CRUD

**Goal:** Create, read, update, and delete tasks while keeping each user's data private.

**Read first:** `app/schemas.py`, `app/store.py`, `app/routers/tasks.py`, and the M2 TODO comments in those files.

### Tasks

1. **`TASK M2.1` — Priority.** In `app/schemas.py`, add `priority` to `TaskCreate` with default `3` and range `1–5`; add it to `TaskUpdate` and `TaskPublic`. In `app/store.py`, set it when creating a task.
2. **`TASK M2.2` — List storage.** In `app/store.py`, return only the owner's tasks.
3. **`TASK M2.3` — Read storage.** In `app/store.py`, get one task only if its owner matches.
4. **`TASK M2.4` — Update storage.** In `app/store.py`, update only provided fields and enforce ownership.
5. **`TASK M2.5` — Delete storage.** In `app/store.py`, delete only an owned task and report whether it existed.
6. **`TASK M2.6` — Create route.** In `app/routers/tasks.py`, create an owned task and return `201`.
7. **`TASK M2.7` — Read route.** Return an owned task or `404` when missing/not owned.
8. **`TASK M2.8` — Update route.** Reject an empty patch with `422`, return the updated task, or `404`.
9. **`TASK M2.9` — Delete route.** Delete an owned task, return `204`, or `404`.
10. **`TASK M2.10` — Tests.** In `tests/test_api.py`, cover default/valid/invalid priority, CRUD success, missing IDs, empty updates, and two-user ownership isolation.

The matching `TASK M2.x` comment appears immediately above the starter code in the named file.

**Acceptance check:** The full task CRUD flow works for an authenticated owner; invalid priority is rejected with `422`; another user receives `404`.

**Reference when stuck:** `solution/app/schemas.py`, `solution/app/store.py`, `solution/app/routers/tasks.py`, and `solution/tests/test_api.py`.

---

## M3 — Pagination

**Goal:** Return a validated page of a user's tasks and an accurate total count.

**Read first:** `TaskPage` in `app/schemas.py`; `read_tasks` in `app/routers/tasks.py`.

### Tasks

1. Keep `limit` between 1 and 100 and `offset` at zero or greater using FastAPI query validation.
2. In the list route, fetch only the current user's tasks.
3. Calculate `total` before slicing the list. Return `items`, `total`, `limit`, and `offset`.
4. Test first page, later page, empty page beyond the end, invalid limit, invalid offset, and user isolation.

**Acceptance check:** Pagination response fields are correct and invalid query values receive `422`.

**Reference when stuck:** `solution/app/routers/tasks.py`, `solution/app/schemas.py`, and `solution/tests/test_api.py`.

---

## M4 — Caching and Redis

**Goal:** Learn TTL, cache-key design, invalidation, and the difference between process memory and shared Redis.

**Read first:** `app/services/cache.py`, `app/routers/tasks.py`, and `compose.yaml`.

### Tasks

1. Implement `TTLCache` in `app/services/cache.py`: keep expiry timestamps, return a miss for expired entries, use a monotonic clock, and remove entries by key prefix.
2. In `app/routers/tasks.py`, cache list responses briefly. Include user ID, limit, offset, and every future filter/sort option in the cache key.
3. Follow the `TASK M4.5` and `TASK M4.6` comments in `app/routers/tasks.py`. Cache list responses and invalidate the affected user's task-list keys after create, update, and delete.
4. Test that reading an empty list, creating a task, and reading again returns the new task.
5. Extension: start Redis with `docker compose --profile redis up -d`, install `redis`, replace the local cache with Redis, serialize response data safely, and test TTL/invalidation across two app processes.

**Acceptance check:** Cache never mixes users or query variants, and task writes do not leave stale pages.

**Reference when stuck:** `solution/app/services/cache.py` and the cache integration in `solution/app/routers/tasks.py`. The reference intentionally uses local memory.

---

## M5 — Rate limiting

**Goal:** Limit repeated registration/login attempts and return a useful `429`.

**Read first:** `app/services/rate_limit.py`, `app/core/config.py`, `app/routers/auth.py`.

### Tasks

1. Implement a per-client sliding window using timestamps and a lock.
2. Remove expired timestamps before checking the request count.
3. Return a positive retry delay when the limit is reached.
4. Implement `limit_auth_requests` to raise `429 Too Many Requests` and set `Retry-After`.
5. Attach the dependency to registration and login only.
6. Test allowed, blocked, and expired-window requests. Document that this in-memory design is per process.
7. Extension: move the counter to Redis with atomic updates and test across multiple API workers.

**Acceptance check:** Auth endpoints throttle excess requests and return `Retry-After`; unrelated endpoints remain unaffected.

**Reference when stuck:** `solution/app/services/rate_limit.py`, `solution/app/routers/auth.py`, and `solution/tests/test_api.py`.

---

## M6 — WebSockets and Server-Sent Events

**Goal:** Implement bidirectional WebSocket messaging and a user-scoped SSE stream.

**Read first:** `app/routers/realtime.py`, `app/services/events.py`, and the task-create route.

### Tasks

1. Implement `/ws/echo`: accept the connection, read text, send a response, and handle client disconnects.
2. Implement an event bus with a bounded `asyncio.Queue` per subscriber and per-user scoping.
3. Implement subscribe, unsubscribe, and publish. Ensure slow clients cannot grow queues without limit.
4. Implement the SSE generator using `data: <JSON>\\n\\n` frames. Unsubscribe in `finally`.
5. Require authentication on `/api/v1/events/tasks` and stream only the current user's events.
6. Follow `TASK M6.8` in `app/routers/tasks.py` and publish an event after the task has been stored.
7. Test WebSocket echo, missing SSE authentication, event delivery, isolation between users, and disconnect cleanup.

**Acceptance check:** WebSocket clients can exchange messages; SSE clients receive only their own task events and release subscriptions when they disconnect.

**Reference when stuck:** `solution/app/routers/realtime.py`, `solution/app/services/events.py`, and `solution/app/routers/tasks.py`.

---

## M7 — Signed webhooks

**Goal:** Verify a webhook's signature against the exact raw body before processing its JSON.

**Read first:** `app/routers/webhooks.py`, `app/core/config.py`, and `WebhookPayload` in `app/schemas.py`.

### Tasks

1. Read the raw request body bytes.
2. Calculate HMAC-SHA256 with `WEBHOOK_SECRET` and compare signatures using a constant-time comparison.
3. Reject missing/invalid signatures with `401` before JSON parsing.
4. Parse and validate the event payload; return `422` for malformed or invalid JSON.
5. Test a valid signature, invalid signature, modified body, and malformed payload.
6. Write down how production replay protection, timestamp checks, event-ID idempotency, and provider-specific signature formats would work.

**Acceptance check:** Changing even one body byte invalidates the signature, and invalidly signed payloads are never processed.

**Reference when stuck:** `solution/app/routers/webhooks.py`, `solution/app/schemas.py`, and `solution/tests/test_api.py`.

---

## M8 — Background work

**Goal:** Use FastAPI `BackgroundTasks` for a small demo and understand why it is not a durable queue.

**Read first:** `app/routers/jobs.py`, `app/store.py`.

### Tasks

1. Implement the in-memory job store functions with job ownership.
2. Implement a short `process_job` callback that updates its job status.
3. Return `202 Accepted` and a job ID when work is scheduled.
4. Protect job status so only its owner can read it.
5. Test job creation, completion, unknown IDs, and cross-user access.
6. Explain in a test note or README entry why a process crash can lose background work.

**Acceptance check:** The demo job completes during normal operation and another user cannot inspect its status.

**Reference when stuck:** `solution/app/routers/jobs.py` and `solution/app/store.py`.

---

## M9 — Durable workers and message brokers

**Goal:** Move work out of the web process and learn delivery, acknowledgement, retries, and idempotency.

**Start with one technology.** Do not install every broker for one API.

| Choice | Lab | Local service |
|---|---|---|
| RabbitMQ | Publish a task; consume, acknowledge, retry, and handle a failed message | `docker compose --profile rabbitmq up -d` |
| Celery | Run Python tasks in a separate worker; inspect retry and task state | RabbitMQ or Redis profile |
| AWS SQS | Send/receive, visibility timeout, and at-least-once delivery | `docker compose --profile sqs up -d` |
| Kafka | Produce/consume events, consumer groups, and offsets | `docker compose --profile kafka up -d` |
| BullMQ | Redis-backed worker queue in a Node companion experiment | `docker compose --profile redis up -d` |

### Tasks

1. Create broker setup/producer code under `app/services/` and a worker entry point under `workers/`.
2. Keep the HTTP handler short: validate, enqueue, return `202` and a job/event ID.
3. Implement a consumer that acknowledges only successful processing.
4. Choose retry/backoff behavior and explain what happens after retry exhaustion.
5. Make processing idempotent and test duplicate deliveries, failure, retry, and worker restart.
6. Keep BullMQ in a separate `experiments/bullmq/` Node project. It is not a Python queue.
7. Keep Kafka's event-log/stream model distinct from a conventional task queue.

**Acceptance check:** API and worker run as separate processes; failures and retries are observable; duplicate messages do not duplicate side effects.

**Reference when stuck:** `solution/` contains only the simple in-process job example. Broker workers are your deliberate extension exercise.

---

## M10 — Database and production-shaped architecture

**Goal:** Replace in-memory state, document operations, and make the app robust across restarts and multiple processes.

### Tasks

1. Add a database and migrations. Replace user/task/job dictionaries behind repository functions.
2. Add integration tests for persistence across app restart and isolated test data.
3. Use shared infrastructure for multi-process caching, rate limits, realtime events, and durable work.
4. Validate configuration at startup; keep secrets out of code and version control.
5. Add structured logs and readiness checks without logging credentials or tokens.
6. Document how to start the API, database, broker, and worker separately.
7. Update root README and this milestone file to match the system you actually built.

**Acceptance check:** A new learner can follow the docs to configure services, run migrations/tests, and start the API and worker; durable and ephemeral state are clearly distinguished.

---

## Progress checklist

- [ ] M1 — Authentication and authorization
- [ ] M2 — Task schemas and CRUD
- [ ] M3 — Pagination
- [ ] M4 — Caching and Redis
- [ ] M5 — Rate limiting
- [ ] M6 — WebSockets and SSE
- [ ] M7 — Signed webhooks
- [ ] M8 — Background work
- [ ] M9 — Durable workers and message brokers
- [ ] M10 — Database and production-shaped architecture
