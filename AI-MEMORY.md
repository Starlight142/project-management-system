# AI Context & Project Memory (AI-MEMORY.md)

> Primary knowledge base and architectural context for AI coding assistants working on the **AI-Powered Project Management System**. Read this document alongside `AGENTS.md` and `docs/PROJECT-BLUEPRINT.md` before taking action.

---

## 1. Project Overview & Confirmed Requirements

- **Product Concept**: Jira-inspired **General-Purpose Project Management Web Application** supporting diverse project types (not limited to media/content production), combined with **SaaS Subscription** and **Machine Learning Research**.
- **Design Identity**: Inspired by Jira workflows (Project, Issue/Task, Workflow, Board, List, Timeline, Activity, Permissions), with original naming, UI, and UX (no direct copying of Jira branding or screens).
- **Project Constraints**:
  - Undergraduate capstone project developed by **2 Developers**.
  - Target delivery in **October** (**2027 is the current planning assumption**; must be confirmed against official academic calendar).
  - Primary platform: **Responsive Web Application** (Desktop Jira-inspired layout + Mobile Browser responsive support).
  - **No Desktop Application** will be built.
  - **Future Mobile Phase**: React Native + Expo (Android/iOS) sharing the same FastAPI REST API, Auth, and PostgreSQL database, built only after the Web App is stable.
  - **SaaS Monetization**: Monthly and annual billing cycles, 14-day Free Trial, and Additional Member Add-ons (payment simulation/sandbox in capstone scope).
  - **AI Research Core**: Machine Learning focused on estimation, delay risk prediction, and workflow recommendations with evidence-based experimental evaluation.

---

## 2. Non-Negotiable Rules & Engineering Guardrails

1. **NEVER TOUCH `PROJECT-HANDOVER.md`**: Permanently git-ignored (`!! PROJECT-HANDOVER.md`).
2. **NO EMOJIS / NO AI PRAISE**: Keep code, UI, docs, and logs objective and clean.
3. **DO NOT RESTORE DELETED LEGACY CODE**: Never recreate `learning/`, `year4-extensions/`, `integrations/`, `cms_database`, or `modules/legal/`.
4. **DUAL-LOGGING**: Record changes in BOTH `docs/PROJECT-DEVELOPMENT-LOG.md` and `docs/PROJECT-DEVELOPMENT-LOG.html`.
5. **BACKEND-FIRST SECURITY**: Enforce Auth, 6-Role RBAC, Workspace Isolation, and Subscription Entitlements on FastAPI endpoints.
6. **INCREMENTAL MODULE DELIVERY**: Build and test one module at a time (do not generate the entire system in one prompt).
7. **AI ANTI-DATA-LEAKAGE**: Separate `Estimated Duration`, `Actual Lead Time`, and `Effort Time`; exclude post-prediction features; compare against baselines; separate real vs synthetic data; require workspace consent/isolation policy.
8. **LEGACY BOUNDARY**: Keep `legacy/master/` (Draftly v1, also archived on branch `archive/draftly-v1`) strictly as Legacy Reference; new codebase lives in `PMS-master/` (`frontend/`, `backend/`, `database/`, `mobile/`), with target GitHub repository name `project-management-system`.
9. **AUTONOMOUS SKILLS**: Workspace rule `.agents/rules/auto-skills.md` + `tools/ai-skills/rules/auto-skills.md` instruct the agent to load matching installed skills (`ponytail`, `lean-build`, `investigate-first`, `surgical-patch`, `safe-refactor`, `migration`, `ui-styling`, `design-system`, `ui-ux-pro-max`, `ui-unslop`, `design-taste-frontend`, `diagram-design`, `ponytail-review`, `ponytail-audit`, `caveman-review`, `verify-and-stop`, `humanizer`, `slides`, `caveman-commit`, `draftly-portable`, `task-observer`, `hf-cli`) automatically.

---

## 3. Three-Group Scope & Priority

### Group 1: Core Project Management (Must Have / Should Have)
- **Must Have**: Authentication, Workspace (Solo & Team on shared data model), Members & Invitation (Invite Link/Code with `Pending`/`Accepted`/`Expired`/`Revoked`; Email invite optional), 6-Role RBAC, Project Management, Task & Sub-task (`PROJ-001` keys, Dependencies), Configurable Workflow, Kanban Board (Drag & Drop), List View (Search/Filter/Sort), Basic Review & Approval (`Changes Requested` / `Approved` decoupled from `Done` unless configured), Work Updates & Comments, In-App Notifications, Activity Log, Time Tracking (`Estimated`, `Lead Time`, `Effort Time`), Descriptive Analytics, Overview Dashboard.
- **Should Have**: Project/Workflow Templates, Milestones & Timeline/Calendar views, File Attachment Upload (MVP starts with External Links).

### Group 2: SaaS & Subscription (Capstone Simulation Scope)
- **Plans**:
  - `Free`: 0 THB, 1 Active Project, 2 Included Members (no add-on seats proposed).
  - `Plus`: 100 THB/month (1,000 THB/year proposed), 3 Active Projects, 5 Included Members, supports Additional Members (20 THB/seat/month or 200 THB/seat/year proposed).
  - `Team`: 249 THB/month (2,490 THB/year proposed), 10 Active Projects, 10 Included Members, supports Additional Members.
  - `Business`: TBD.
- **Mechanics**: 14-day Team Trial (auto-downgrade to Free without unauthorized auto-charge; never auto-delete user data when exceeding Free limits — use grace period + read-only/archive policy), Upgrade/Downgrade, Proration on mid-cycle add, Seat & Project Limit Entitlement checks in Backend, Payment History & Payment Sandbox/Simulation.

### Group 3: AI Intelligence (Research Highlight)
- **RQ1 / AI 1 — Task Time Estimation**: Predict Lead Time, compare user estimate vs model prediction vs actual duration.
- **RQ2 / AI 2 — Delay Risk Prediction**: Classify delay risk with contributing factors using only features known at prediction time.
- **RQ3 / AI 3 — Workflow Recommendation**: Rule-based/analytical bottleneck detection explaining suggestions from workspace data.
- **Models & Metrics**: Regression (Dummy/Median Baseline, Linear, Random Forest, Gradient Boosting -> MAE, RMSE, R-squared); Classification (Baseline, Logistic Regression, Random Forest -> Precision, Recall, F1, ROC-AUC/PR-AUC).

### Explicit Out-of-Scope
- Desktop application, Template marketplace, Large enterprise integrations, Production real-money payment gateway, General-purpose AI chatbot, Self-hosted LLM fine-tuning, Advanced automation builder, Automatic task assignment, Cross-workspace training without consent/isolation policy.

---

## 4. Six-Role RBAC Model

| Role | Scope | Key Responsibilities |
| :--- | :--- | :--- |
| `Platform Admin` | Platform | Manage global users, workspaces, plans, and system data |
| `Workspace Owner` | Workspace | Own workspace, manage subscription/billing, appoint admins |
| `Workspace Admin` | Workspace | Manage members, workspace settings, and delegated permissions |
| `Project Manager` | Project | Manage project, workflow, task assignment, and reviews (project-scoped; does not auto-grant Workspace Admin) |
| `Member` | Workspace/Project | Execute assigned tasks, log time, comment, submit for review |
| `Viewer` | Workspace/Project | Read-only access to permitted resources |

- **Workspace Types**: `Solo` and `Team` are workspace types (not roles) sharing identical Project/Task/Workflow/TimeLog schemas.

---

## 5. Technology Stack & Architecture

| Layer | Technology |
| :--- | :--- |
| **Web Frontend** | React, Vite, TypeScript, Tailwind CSS, shadcn/ui, React Router, TanStack Query, TanStack Table, dnd-kit, Recharts |
| **Backend API** | Python, FastAPI, Pydantic, SQLAlchemy, Alembic, JWT or Session Auth (single secure strategy) |
| **Database** | PostgreSQL (Native local primary on `localhost:5432`; optional Docker Compose) |
| **AI / ML** | pandas, NumPy, scikit-learn, matplotlib, joblib |
| **Future Mobile** | React Native + Expo + TypeScript (reusing FastAPI REST API) |

- **Architecture**: **Modular Monolith** (`Web / Future Mobile -> FastAPI REST API -> PostgreSQL + scikit-learn ML Module`). AI models are accessed only through Backend endpoints.

---

## 6. Target VS Code Directory Structure & Team Split

- `PMS-master/frontend/src/features/`: Dev 1 (`auth`, `workspace`, `members`, `permissions`, `invitations`, `subscription`) | Dev 2 (`projects`, `tasks`, `kanban`, `workflow`, `review`, `tracking`, `notifications`, `ai`) | Optional (`template`).
- `PMS-master/backend/app/modules/`: Dev 1 (`auth`, `workspace`, `member`, `permission`, `invitation`, `subscription`) | Dev 2 (`project`, `task`, `workflow`, `review`, `tracking`, `notification`, `ai/{dataset,preprocessing,training,evaluation,prediction,saved_models}`).
- `PMS-master/mobile/` (Future phase — do not implement initially), `PMS-master/database/seed/`, `docs/` (Specs + `docs/team/` + `docs/academic/` + `docs/year-4-capstone/`).

---

## 7. Phased Roadmap (Phase 0 – Phase 5) & Milestones

- **Phase 0 (Dec 2026 – Jan 2027 | M1)**: Research, UI Design, ERD, API Contract, Repo/Vite/FastAPI/PostgreSQL bootstrap.
- **Phase 1 (Feb – Mar 2027 | M2, M3)**: Auth, Workspace, Members, 6-Role RBAC (Dev 1) + Project Base (Dev 2).
- **Phase 2 (Apr – May 2027 | M4)**: Invitations & Permission integration (Dev 1) + Task, Workflow, Kanban, Review/Approval, Time Tracking, Notification Service (Dev 2).
- **Phase 3 (Jun 2027 | M5, M6)**: Subscription, Trial, Billing Simulation, Notification UI (Dev 1) + Descriptive Analytics, Dataset Capture (300–500 target), Baseline Model (Dev 2).
- **Phase 4 (Jul – Aug 2027 | M7)**: AI Dashboard UI & Data Quality Support (Dev 1) + Train/Evaluate Time Estimation & Delay Risk, Workflow Recommendation, Prediction API (Dev 2).
- **Phase 5 (Sep – Oct 2027 | M8)**: Usability/Permission/Billing Testing (Dev 1) + AI Evaluation, Integration Testing, Deployment, Final Report & Demo (Dev 2).

---

## 8. Open Decisions Register (Do Not Assume Final Answers)

- **Product/UX**: Product brand name; PM default inheritance from Workspace role; standard vs per-project review workflow; MVP notification event list; Invite expiry/usage limits; External links only vs file upload (local vs object storage); Templates/Timeline/Calendar/Milestones in MVP vs Should Have; Private vs Workspace-visible project default; whether `Viewer` consumes a paid seat.
- **Subscription**: Final annual Plus/Team prices; Additional Member price; max seat caps; full vs partial Team features in Trial; one-trial-per-workspace policy; grace period & proration/refund rules; payment simulation UX.
- **AI/Research**: `Task Type` & `Complexity` taxonomy; target user study cohort; primary target (`Lead Time` proposed vs `Effort Time`); formal `Delay` label definition; consent/privacy policy for dataset collection; minimum real dataset size.
- **Schedule**: Confirm actual October submission year (2027 assumption), thesis defense date, and user testing dates.

---

## 9. Legacy Reference (`legacy/master/` & Branch `archive/draftly-v1` — Draftly v1)

The legacy Draftly Content Production Management System is archived in `legacy/master/` (and preserved cleanly on Git branch `archive/draftly-v1`) solely as a historical reference:
- `legacy/master/backend`: Express 5.2, Mongoose, MongoDB `content_management`, WebSocket `ws` (Port 5000).
- `legacy/master/admin-web`: Next.js 16, React 19 (Port 3000).
- `legacy/master/mobile-app`: Bare React Native 0.87 (`com.draftly`, Metro 8081).
- `legacy/tests/robot`: 28/28 legacy Robot Framework suites; `legacy/master/backend`: 39/39 legacy native tests.
