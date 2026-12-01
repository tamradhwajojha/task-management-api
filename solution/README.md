# Solution Reference

This folder is a standalone copy of the completed FastAPI learning application. Use it as an answer key only after attempting the corresponding task in the top-level [`Milestone.md`](../Milestone.md).

## Run the reference

From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
uvicorn app.main:app --reload
```

In another terminal, with the environment activated:

```bash
python -m unittest discover -s tests -v
```

The reference has the same learning-only limitations as the root application: in-memory data and process-local cache, rate limit, events, and job status. It is not production software. Do not put real secrets in `.env` or commit that file.

For the API walkthrough, endpoints, optional infrastructure, and explanations of the examples, see the root [README.md](../README.md). Edit the top-level `app/` while learning; keep this folder unchanged as your reference.
