-- Idempotent local PostgreSQL initialization script for AI-Powered Project Management System.
-- Run against the default 'postgres' maintenance database:
--   "C:\Program Files\PostgreSQL\19\bin\psql.exe" -U postgres -h localhost -p 5432 -f database/init_local.sql
-- Domain tables are created via Alembic migrations in backend/alembic/, not here.

SELECT 'CREATE DATABASE ai_pm_dev'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'ai_pm_dev')\gexec

\c ai_pm_dev

SELECT current_database(), version();
