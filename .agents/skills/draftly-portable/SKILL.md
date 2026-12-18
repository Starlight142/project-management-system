---
name: draftly-portable
description: Complete portable machine-migration and environment bootstrap skill for the AI-Powered Project Management System (and Legacy Draftly v1 reference in legacy/master/). Use when moving the repository to a new PC, initializing a fresh AI session, verifying services (PostgreSQL, FastAPI, React + Vite), or checking team ownership and rules.
---

# Portable Machine Migration & Setup Skill (AI-Powered Project Management System)

Use this skill whenever the user moves the repository to a new PC, starts a fresh session, or asks to set up, verify, or orient on the **AI-Powered Project Management System** (with `legacy/master/` and branch `archive/draftly-v1` preserved strictly as Legacy Draftly v1 Reference).

---

## 1. Non-Negotiable Project Invariants & Guardrails

1. **NEVER TOUCH `PROJECT-HANDOVER.md`**: Permanently git-ignored (`!! PROJECT-HANDOVER.md`). Never read, create, edit, or stage it.
2. **NO EMOJIS / NO AI PRAISE**: Keep all code, UI text, docs, logs, and commit messages clean, objective, and free of decorative emojis.
3. **DO NOT RESTORE DELETED LEGACY CODE**: Never restore `learning/`, `modules/legal/`, `year4-extensions/`, `integrations/`, or `cms_database`.
4. **MANDATORY DUAL-LOGGING**: Record every completed change in BOTH `docs/PROJECT-DEVELOPMENT-LOG.md` and `docs/PROJECT-DEVELOPMENT-LOG.html`.
5. **BACKEND-FIRST SECURITY**: Enforce Auth, 6-Role RBAC (`Platform Admin`, `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member`, `Viewer`), Workspace Isolation, and Subscription Entitlements on FastAPI endpoints.
6. **INCREMENTAL MODULE DELIVERY**: Build and test one module at a time (`docs/roadmap.md`), never all subsystems at once.
7. **AI ANTI-DATA-LEAKAGE**: Strictly separate `Estimated Duration`, `Actual Lead Time`, and `Effort Time`; use only features known at `T_predict`; compare against baselines; separate real vs synthetic data.
8. **LEGACY BOUNDARY (`legacy/master/`)**: Keep Draftly v1 code inside `legacy/master/` read-only as Legacy Reference; new code belongs in `PMS-master/` (`frontend/`, `backend/`, `database/`, and post-web `mobile/`). Target GitHub repo name: `project-management-system`.

---

## 2. Team Ownership & Autonomous Skills

- **Dev 1 (`docs/team/DEV-1-PLATFORM-SAAS.md`)**: `auth`, `workspace`, `member`, `permission`, `invitation`, `subscription`.
- **Dev 2 (`docs/team/DEV-2-PROJECT-AI.md`)**: `project`, `task`, `workflow`, `review`, `tracking`, `notification`, `ai`.
- **Shared Contract (`docs/team/SHARED-CONTRACT-AND-HANDOFF.md`)**: Core router, DB base, Alembic migrations, Notification Event Contract, RBAC/Entitlement dependencies.
- **Autonomous Skills**: Follow `.agents/rules/auto-skills.md` to select installed skills (`ponytail`, `lean-build`, `investigate-first`, `surgical-patch`, `safe-refactor`, `migration`, `ui-styling`, `design-system`, `ui-ux-pro-max`, `ui-unslop`, `design-taste-frontend`, `diagram-design`, `ponytail-review`, `ponytail-audit`, `caveman-review`, `verify-and-stop`, `humanizer`, `slides`, `caveman-commit`) automatically.

---

## 3. New Machine Bootstrap

### Step 1: Install Workspace AI Skills & Rules
```powershell
powershell -ExecutionPolicy Bypass -File .\tools\ai-skills\install-skills-to-machine.ps1
```

### Step 2: Target Stack (AI-Powered Project Management System — inside `PMS-master/`, GitHub repo: `project-management-system`)
1. **PostgreSQL (Native Local Primary / Docker Optional)**:
   ```powershell
   cd PMS-master
   Copy-Item .env.example .env
   # Native: run database/init_local.sql via psql (see database/README.md)
   # Or Docker: docker compose up -d
   ```
2. **Backend (`PMS-master/backend/` — Python + FastAPI + Alembic, Port `8000`)**:
   ```powershell
   .\backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
   .\backend\.venv\Scripts\python.exe -m pytest backend/tests -v
   .\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --port 8000
   # Swagger UI: http://localhost:8000/docs | Health: http://localhost:8000/health
   ```
3. **Web Frontend (`PMS-master/frontend/` — React + Vite + TypeScript, Port `5173`)**:
   ```powershell
   npm --prefix frontend install
   npm --prefix frontend run lint
   npm --prefix frontend run build
   npm --prefix frontend run dev
   ```

### Step 3: Legacy Reference Stack (`legacy/master/` — Draftly v1 Only)
Use only if explicitly inspecting or running the legacy Draftly v1 archive:
- **Backend (`legacy/master/backend`, Port `5000`, MongoDB `content_management`)**: `npm install`, `npm run seed`, `npm run dev`, `npm test --prefix legacy/master/backend`
- **Admin Web (`legacy/master/admin-web`, Port `3000`)**: `npm install`, `npm run lint`, `npm run build`, `npm run dev`
- **Mobile (`legacy/master/mobile-app`, Metro `8081`)**: `adb reverse tcp:5000 tcp:5000`, `adb reverse tcp:8081 tcp:8081`, `npm run android`
