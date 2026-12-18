# AI-Powered Project Management System (`PMS-master/`)

> **GitHub Repository**: `project-management-system` | **Application Directory**: `PMS-master/`

Application workspace for the **AI-Powered Project Management System** (currently containing the shared foundation plus **Developer 1 — Platform & SaaS** placeholders, with Developer 2's modules excluded until Dev 2 begins).

- **Blueprint**: [../docs/PROJECT-BLUEPRINT.md](../docs/PROJECT-BLUEPRINT.md)
- **Team Split Guides**: [DEV-1-PLATFORM-SAAS.md](../docs/team/DEV-1-PLATFORM-SAAS.md) | [DEV-2-PROJECT-AI.md](../docs/team/DEV-2-PROJECT-AI.md) | [SHARED-CONTRACT-AND-HANDOFF.md](../docs/team/SHARED-CONTRACT-AND-HANDOFF.md)

---

## Directory Layout

- `backend/` — FastAPI + SQLAlchemy + Alembic (`core/`, `database/`, `/health`, `/docs`, Dev 1 module placeholders)
- `frontend/` — React + Vite + TypeScript + Tailwind CSS v4 shell (Dev 1 feature placeholders)
- `database/` — Native PostgreSQL initialization SQL (`init_local.sql`) and `seed/`
- `mobile/` — Future phase placeholder (React Native + Expo, post-Web)
- `.env.example` — Non-secret environment defaults (`localhost:5432`, `ai_pm_dev`)
- `docker-compose.yml` — Optional PostgreSQL container alternative

---

## Quickstart (Run Inside `PMS-master/`)

```powershell
cd PMS-master
Copy-Item .env.example .env
```

### 1. Database (PostgreSQL Native Primary / Docker Optional)
- **Native PostgreSQL**: See [database/README.md](./database/README.md) and run `database/init_local.sql` via `psql`.
- **Docker Alternative**: `docker compose up -d`

### 2. Backend (`backend/`, Port `8000`)
```powershell
.\backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\backend\.venv\Scripts\python.exe -m pytest backend/tests -v
.\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --port 8000
# Swagger UI: http://localhost:8000/docs | Health: http://localhost:8000/health
```

### 3. Frontend (`frontend/`, Port `5173`)
```powershell
npm --prefix frontend install
npm --prefix frontend run lint
npm --prefix frontend run build
npm --prefix frontend run dev
```
