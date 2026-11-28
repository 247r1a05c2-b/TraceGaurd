# TraceGaurd — AI-Powered DevOps Incident Commander

TraceGaurd is an incident-response engineering project that combines website/client monitoring, event correlation, a LangGraph investigation workflow, retrieval-assisted runbook evidence, Gemini-assisted reasoning, safety guardrails, human approval and an auditable remediation demo.

> **Honest scope:** The included remediation executor is simulated and allow-listed. It does not run arbitrary shell, Kubernetes or production infrastructure commands. Live production remediation requires a separately authenticated infrastructure adapter and post-action telemetry verification.

## Portfolio highlights

- FastAPI backend and React + TypeScript dashboard.
- Client registration, heartbeat and HTTP health checks.
- Incident ingestion, scenario simulation and event normalization.
- LangGraph multi-agent investigation and agent traces.
- Runbook/history retrieval and optional Gemini reasoning.
- Root-cause hypotheses, confidence, evidence and diagnosis steps.
- Default-deny guardrails and explicit engineer approval.
- Persisted users, sessions, clients and audit records through SQLAlchemy.
- Backend tests, frontend build and container-build CI jobs.

## Architecture

```text
React + TypeScript dashboard
          |
          v
      FastAPI API  ---- PostgreSQL (recommended for hosted use)
          |
          +---- Client monitoring / event ingestion
          |
          v
   LangGraph investigation
          |
          +---- Correlation + noise filtering
          +---- Runbook/history retrieval
          +---- Gemini reasoning (optional)
          +---- Diagnosis and proposed actions
          |
          v
     Safety guardrails
          |
     Human approval gate
          |
          v
 Allow-listed simulated executor
          |
     Audit + verification record
```

## Local setup

### 1. Backend

Use Python 3.12 or newer.

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ..
```

Copy `backend/.env.example` to `backend/.env` and set a unique local secret/password. Then run:

```powershell
uvicorn backend.app.main:app --reload --port 8000
```

API health: `http://localhost:8000/health`

### 2. Frontend

```powershell
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL=http://localhost:8000` in `frontend/.env.local` if the API is not served through the same origin. The demo email can be prefilled with `VITE_DEMO_EMAIL`; passwords are entered by the user and must not be placed in frontend environment variables.

## Configuration

Backend settings:

| Variable | Required | Purpose |
|---|---:|---|
| `TRACEGAURD_ENV` | Production | Set to `production` to enable production checks |
| `TRACEGAURD_SECRET` | Production | Random signing secret, at least 32 characters |
| `DEMO_ENGINEER_EMAIL` | Recommended | Engineer account email |
| `DEMO_ENGINEER_PASSWORD` | Production | Initial engineer password, at least 10 characters |
| `CORS_ORIGINS` | Production | Comma-separated exact frontend origins |
| `DATABASE_URL` | Hosted | PostgreSQL connection string |
| `GEMINI_API_KEY` | Optional | Server-side Gemini key |
| `GEMINI_MODEL` | Optional | Defaults to `gemini-2.5-flash` |
| `SESSION_HOURS` | Optional | Session duration, 1–168 hours |

Development-only demo credentials are available when `TRACEGAURD_ENV` is not production. Production mode does not use a built-in signing secret or built-in demo password. Never commit `.env` files or secrets.

## Tests

```powershell
pip install -r backend/requirements.txt pytest
pytest backend/tests -q
cd frontend
npm ci
npm run build
```

GitHub Actions runs backend tests, the frontend production build and container builds on pushes and pull requests to `main`.

## Key API routes

- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `GET /api/v1/clients`
- `POST /api/v1/clients`
- `POST /api/v1/clients/{client_id}/heartbeat`
- `POST /api/v1/clients/{client_id}/check`
- `POST /api/v1/clients/{client_id}/simulate-incident`
- `GET /api/v1/incidents`
- Incident analysis, approval, execution, metrics and audit routes.

## Deployment checklist

1. Set `TRACEGAURD_ENV=production`.
2. Generate a unique `TRACEGAURD_SECRET` with at least 32 characters.
3. Set a strong `DEMO_ENGINEER_PASSWORD`; do not use the development demo password.
4. Set `CORS_ORIGINS` to the exact deployed frontend origin(s).
5. Configure managed PostgreSQL with `DATABASE_URL`; SQLite is for local development only.
6. Set `GEMINI_API_KEY` as a server-side secret if Gemini analysis is enabled.
7. Verify `/health`, login, incident analysis, approval and audit flows after deployment.

## Current limitations and next production steps

- The included remediation executor is intentionally simulated. A real adapter needs provider-specific credentials, narrow permissions, approval binding, idempotency and post-action verification.
- Incident/event workflow state is currently held in the application store; use a persistent incident/event repository before multi-instance or serverless deployment.
- Website monitoring should be restricted to explicitly approved public targets before exposing the service to untrusted users.
- Add distributed rate limiting, per-user roles and tenant isolation before multi-tenant production use.
- A successful CI build does not prove that external Gemini credentials or a hosted deployment are configured correctly.

## License

MIT
