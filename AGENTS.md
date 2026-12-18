# Agent Instructions & Operational Guidelines (AGENTS.md)

Welcome, AI Agent. This repository is pivoting to the **AI-Powered Project Management System** (a Jira-inspired general-purpose Project Management Web Application with SaaS Subscription and Machine Learning research, built by 2 Developers).

Before performing any action, read:
- [AI-MEMORY.md](./AI-MEMORY.md) — system architecture, stack, scope, roles, and open decisions
- [docs/PROJECT-BLUEPRINT.md](./docs/PROJECT-BLUEPRINT.md) — canonical project blueprint (Single Source of Truth)
- Team work-split guides in `docs/team/`:
  - [DEV-1-PLATFORM-SAAS.md](./docs/team/DEV-1-PLATFORM-SAAS.md) (Developer 1: Platform & SaaS)
  - [DEV-2-PROJECT-AI.md](./docs/team/DEV-2-PROJECT-AI.md) (Developer 2: Project Management & AI)
  - [SHARED-CONTRACT-AND-HANDOFF.md](./docs/team/SHARED-CONTRACT-AND-HANDOFF.md) (Joint contracts & PR coordination)

---

## 1. Prime Directives (Non-Negotiable Rules)

1. **NEVER TOUCH OR MODIFY `PROJECT-HANDOVER.md`**:
   - This file is permanently locked and ignored in `.gitignore`. Do not read, create, edit, rewrite, or attempt to track it in Git.
2. **NO UNNECESSARY EMOJIS / NO AI PRAISE**:
   - Keep all code, UI text, logs, documentation, and commit messages professional, concise, and realistic.
   - Do not use decorative emojis. Avoid conversational flattery or exaggerated claims.
3. **DO NOT RESTORE DELETED LEGACY CODE**:
   - `learning/` directory is deleted.
   - `master/backend/src/year4-extensions/` and `master/backend/src/integrations/` are deleted.
   - `cms_database` MongoDB database was dropped (legacy active DB was `content_management`).
   - `legalarticles` collection, model, and `modules/legal` backend module are permanently removed.
4. **DOCUMENT ALL CHANGES IN BOTH LOGS**:
   - Every task or code/doc update must be recorded in BOTH:
     - `docs/PROJECT-DEVELOPMENT-LOG.md` (Markdown format)
     - `docs/PROJECT-DEVELOPMENT-LOG.html` (Interactive Web format)
5. **GIT FEATURE BRANCH & PULL REQUEST WORKFLOW**:
   - Do not push untested feature code directly to `main`.
   - Use feature/fix branches (`feature/<name>`, `fix/<name>`) and open Pull Requests with cross-module review from the other developer before merging.
   - Never commit `.env` or secrets; maintain `.env.example`.
   - Wait for explicit user confirmation before committing or pushing when requested by the user.
6. **FEATURE-BASED OWNERSHIP (2 DEVELOPERS)**:
   - **Dev 1 (Platform & SaaS)** owns `auth`, `workspace`, `member`/`members`, `permission`/`permissions`, `invitation`/`invitations`, `subscription`.
   - **Dev 2 (Project Management & AI)** owns `project`/`projects`, `task`/`tasks`, `kanban`, `workflow`, `review`, `tracking`, `notification`/`notifications`, `ai`.
   - Shared core files (`PMS-master/backend/app/core/*`, `api/v1/router.py`, `database/base.py`, Alembic migrations, `PMS-master/frontend/src/services/`, `routes/`, `types/`) require joint agreement and PR review.

---

## 2. Engineering & AI Guardrails

1. **Backend-First Security & Workspace Isolation**:
   - Every endpoint touching Workspace, Project, Task, Review, Notification, or Subscription MUST enforce authentication, 6-role RBAC permission checks, workspace boundary isolation, and subscription entitlement checks in the FastAPI backend. Never rely on hiding UI buttons in the frontend.
2. **Incremental Module Delivery (Anti-Big-Bang Rule)**:
   - Build and verify one module at a time following the bootstrap order in [docs/roadmap.md](./docs/roadmap.md). Never instruct an AI assistant to generate all subsystems simultaneously before the base foundation builds and passes tests.
3. **API Contract & Migration Coordination**:
   - Never alter an API contract or Alembic migration affecting the other developer without notifying them and updating [docs/api-contract.md](./docs/api-contract.md) or [docs/database-erd.md](./docs/database-erd.md) in the same PR.
4. **AI Research Integrity & Anti-Data-Leakage**:
   - Strictly separate `Estimated Duration`, `Actual Lead Time`, and `Effort Time`.
   - Never include post-prediction information as ML features (prevent Data Leakage).
   - Always evaluate candidate models against a Baseline and clearly separate real data from synthetic data.
   - Never claim AI reduces work duration without controlled before/after experimental evidence.
   - Never train cross-workspace models without an explicit workspace consent and privacy policy.
5. **Legacy Reference Boundary (`legacy/master/` & `archive/draftly-v1`)**:
   - The existing Draftly v1 codebase moved to `legacy/master/` (with a clean snapshot preserved on Git branch `archive/draftly-v1`) is **Legacy / Reference only**. Do not mix new Vite/FastAPI code into `legacy/`. Place new system code in `PMS-master/` (`frontend/`, `backend/`, `database/`, and future phase `mobile/`). (Target GitHub repository name: `project-management-system`.)
6. **Definition of Done (DoD) Gate**:
   - A feature is complete only when: acceptance criteria pass, backend permissions are verified, error cases are handled, automated tests pass, frontend/backend contracts match, related docs are updated, and PR review is approved.

---

## 3. Autonomous Skill Selection

AI assistants must automatically read and apply matching skills from `.agents/rules/auto-skills.md` without waiting for explicit slash commands. `AGENTS.md` Prime Directives always take precedence.

| Task Context | Auto-Selected Skills |
| :--- | :--- |
| Session start / PC migration / setup | `draftly-portable`, `task-observer` |
| New feature or module development | `lean-build`, `ponytail` |
| Ambiguous bug / root-cause investigation | `investigate-first` |
| Narrow bug fix / small behavior patch | `surgical-patch` |
| Behavior-preserving refactoring | `safe-refactor` |
| Database / Alembic / API schema migration | `migration` |
| Web UI (React + Vite + Tailwind + shadcn/ui) | `ui-styling`, `design-system`, `ui-ux-pro-max` |
| Removing generic AI-styled UI patterns | `ui-unslop`, `design-taste-frontend` |
| Architecture / ERD / Sequence / Workflow diagrams | `diagram-design` |
| Code review / repo audit / completion verification | `ponytail-review`, `ponytail-audit`, `caveman-review`, `verify-and-stop` |
| Technical & academic prose polishing | `humanizer` |
| Presentation slides (HTML + Chart.js) | `slides` |
| Commit message drafting | `caveman-commit` |
| Hugging Face datasets/models (if used) | `hf-cli` |

---

## 4. Quick Command Reference

### Target System (AI-Powered Project Management System — inside `PMS-master/`, GitHub repo: `project-management-system`)
- **Database (PostgreSQL)**: Native local PostgreSQL on `localhost:5432` (`PMS-master/database/init_local.sql`), or optional `docker compose up -d` inside `PMS-master/`
- **Backend (`PMS-master/backend/` — Python + FastAPI + Alembic)**:
  - Migrate: `alembic upgrade head`
  - Run: `.\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --port 8000` (Swagger UI: `http://localhost:8000/docs`)
  - Test: `.\backend\.venv\Scripts\python.exe -m pytest backend/tests -v`
- **Frontend (`PMS-master/frontend/` — React + Vite + TypeScript)**:
  - Dev: `npm --prefix frontend run dev` (Port `5173`)
  - Lint / Build / Test: `npm --prefix frontend run lint`, `npm --prefix frontend run build`, `npm --prefix frontend test`

### Legacy Reference Only (`legacy/master/` — Draftly v1, also on branch `archive/draftly-v1`)
- **Backend (`legacy/master/backend`)**: `npm run seed`, `npm run dev` (Port `5000`), `npm test --prefix legacy/master/backend`
- **Admin Web (`legacy/master/admin-web`)**: `npm run dev` (Port `3000`), `npm run lint`, `npm run build`
- **Mobile (`legacy/master/mobile-app`)**: `adb reverse tcp:5000 tcp:5000`, `adb reverse tcp:8081 tcp:8081`, `npm start`, `npm run android`
- **Legacy DB**: `mongodb://127.0.0.1:27017/content_management` (Test Password: `123456` — `admin@studio.com`, `manager@studio.com`, `member@studio.com`)
