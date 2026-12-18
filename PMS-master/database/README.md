# Database Setup Guide (Developer 1 & Developer 2)

This directory contains local PostgreSQL initialization scripts and future seed placeholders for the AI-Powered Project Management System.

## 1. Environment Configuration

Copy `.env.example` inside `PMS-master/` to `.env` before starting the backend or running migrations:

```powershell
cd PMS-master
Copy-Item .env.example .env
```

Default connection settings target a local PostgreSQL instance on `localhost:5432` with database `ai_pm_dev`:

```text
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/ai_pm_dev
```

Update `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `DATABASE_URL` in your local `.env` if your local PostgreSQL credentials differ. Do not commit `.env`.

## 2. Option A: Native Local PostgreSQL (Primary Setup)

Ensure your local PostgreSQL service is running on `localhost:5432`, then run `database/init_local.sql` using `psql` to create the `ai_pm_dev` database idempotently.

On Windows with PostgreSQL 19 installed at the standard path:

```powershell
& "C:\Program Files\PostgreSQL\19\bin\psql.exe" -U postgres -h localhost -p 5432 -f database/init_local.sql
```

On macOS/Linux (or if `psql` is on `PATH`):

```bash
psql -U postgres -h localhost -p 5432 -f database/init_local.sql
```

`init_local.sql` only ensures the `ai_pm_dev` database exists and verifies the connection. Domain tables are managed separately by Alembic migrations in `backend/alembic/`.

## 3. Option B: Docker PostgreSQL (Optional Alternative)

If you prefer running PostgreSQL in a container instead of a native installation, start the `postgres` service from `PMS-master/`:

```powershell
docker compose up -d
```

The `docker-compose.yml` service reads `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, and `POSTGRES_PORT` from `.env` (defaulting to `postgres` / `postgres` / `ai_pm_dev` on port `5432`) and exposes the database on `localhost:5432`.
