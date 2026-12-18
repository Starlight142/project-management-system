# Project: AI-Powered Project Management System

## Architecture

A Jira-inspired **General-Purpose Project Management Web Application** with **SaaS Subscription** and **Machine Learning Research**, built by a 2-developer team using a **Modular Monolith** architecture:

1. **Web Frontend (`PMS-master/frontend/`)**: React + Vite + TypeScript + Tailwind CSS + shadcn/ui + React Router + TanStack Query/Table + dnd-kit + Recharts (Desktop Jira-inspired layout + Mobile Browser Responsive Design).
2. **Backend API (`PMS-master/backend/`)**: Python + FastAPI + Pydantic + SQLAlchemy + Alembic + PostgreSQL, exposing `/api/v1/*` REST endpoints and encapsulating the `scikit-learn` ML module.
3. **Future Mobile (`PMS-master/mobile/`)**: React Native + Expo + TypeScript (planned after Web App completion, sharing the exact same FastAPI REST API and PostgreSQL database).
4. **Legacy Reference (`legacy/master/` & branch `archive/draftly-v1`)**: Previous Draftly v1 Content Production Management System (Express/MongoDB/Next.js/React Native) retained strictly as read-only historical reference.

---

## Feature Inventory (Prioritized for 2 Developers)

| # | Feature | Group | Priority | Owner |
|---|---|---|---|---|
| 1 | Authentication, Profile & Session Security | Core PM | Must Have | Dev 1 |
| 2 | Solo & Team Workspace Management | Core PM | Must Have | Dev 1 |
| 3 | Members & Invitation (Link/Code + Statuses) | Core PM | Must Have | Dev 1 |
| 4 | 6-Role RBAC & Backend Workspace Isolation | Core PM | Must Have | Dev 1 (Enforced by all) |
| 5 | Project CRUD & Multi-View Shell (Overview/Board/List) | Core PM | Must Have | Dev 2 |
| 6 | Task / Sub-task Management & Dependencies (`PROJ-001`) | Core PM | Must Have | Dev 2 |
| 7 | Configurable Workflow & Kanban Board (Drag & Drop) | Core PM | Must Have | Dev 2 |
| 8 | List View (Search, Filter, Sort) | Core PM | Must Have | Dev 2 |
| 9 | Decoupled Task Review, Changes Requested & Approval | Core PM | Must Have | Dev 2 |
| 10 | Work Updates, Comments & Activity Log | Core PM | Must Have | Dev 2 |
| 11 | In-App Notification Service & Event Contract | Core PM | Must Have | Dev 2 (Events from Dev 1 & 2) |
| 12 | Time Tracking (Estimated vs Lead Time vs Effort Time) | Core PM | Must Have | Dev 2 |
| 13 | Descriptive Analytics & Overview Dashboard | Core PM | Must Have | Dev 2 |
| 14 | Subscription Plans (Free/Plus/Team), 14-Day Trial, Seat Limits, Add-ons & Simulation | SaaS | Must Have | Dev 1 |
| 15 | AI 1: Task Time Estimation (Regression + Baseline) | AI Research | Research Highlight | Dev 2 |
| 16 | AI 2: Delay Risk Prediction (Classification + Anti-Leakage) | AI Research | Research Highlight | Dev 2 |
| 17 | AI 3: Workflow Recommendation (Bottleneck Analysis) | AI Research | Research Highlight | Dev 2 |
| 18 | Project/Workflow Templates, Milestones, Timeline/Calendar, File Upload | Core PM | Should Have | Dev 2 |
| 19 | React Native + Expo Mobile App | Mobile | Future Phase | Dev 1 & Dev 2 |

---

## Development Phases & Milestones

*Timeline assumes an October 2027 capstone submission (to be confirmed with institutional calendar).*

| Phase | Period | Milestone | Scope | Dev 1 Focus | Dev 2 Focus | Status |
|---|---|---|---|---|---|---|
| **Phase 0** | Dec 2026 – Jan 2027 | **M1** | Research, UI Design, ERD, API Contract, Repo/Vite/FastAPI/PG Bootstrap | Auth/Workspace UI, Requirements, ERD, API Contract | Project/Task UI, FastAPI+PG+Swagger setup, ERD, API Contract | PLANNED |
| **Phase 1** | Feb – Mar 2027 | **M2, M3** | Foundation & Base Modules | Auth, Workspace, Members, 6-Role RBAC | Project CRUD, API Integration | PLANNED |
| **Phase 2** | Apr – May 2027 | **M4** | Core PM & Collaboration | Permission integration, Invitations, Notification Events | Task, Workflow, Kanban, Review/Approval, Time Tracking, Notification Service | PLANNED |
| **Phase 3** | Jun 2027 | **M5, M6** | SaaS, Analytics & Dataset Capture | Subscription, 14-day Trial, Limits, Billing Simulation, Notification UI | Descriptive Analytics, AI Dataset Pipeline (300–500 target), Baseline Model | PLANNED |
| **Phase 4** | Jul – Aug 2027 | **M7** | AI Intelligence & Web Integration | AI Visualization UI, Data Quality Support | Train/Evaluate ML Models, Prediction API, Anti-Leakage Verification | PLANNED |
| **Phase 5** | Sep – Oct 2027 | **M8** | Testing, Evaluation & Final Delivery | UX Testing, Permission/Billing Tests, Demo | AI Evaluation Report, Integration Testing, Deployment, Demo | PLANNED |
| **Future** | Post-Web | — | Mobile App | Auth/Subscription API reuse | React Native + Expo Mobile App | FUTURE |

---

## Core Interface Contracts

1. **6-Role RBAC & Workspace Scope**:
   - Roles: `Platform Admin`, `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member`, `Viewer`.
   - `Project Manager` is strictly project-scoped and never auto-grants `Workspace Admin`.
   - Every `/api/v1/*` request validates user identity, workspace membership, role permissions, and subscription entitlement on the backend.
2. **Notification Event Contract (Dev 1 -> Dev 2)**:
   - Dev 1 emits domain events (e.g., invitation created/accepted, trial expiring, subscription changed) via a shared service contract into Dev 2's `notification` module.
3. **Decoupled Review & Approval**:
   - Task approval records reviewer, decision (`APPROVED` / `CHANGES_REQUESTED`), timestamp, and comments, and does NOT automatically transition task status to `Done` unless configured in that project's workflow.
4. **AI Time Metrics Separation**:
   - `estimated_duration` (user estimate), `actual_lead_time` (calendar span from start to completion), and `effort_time` (logged active work hours) are stored as distinct fields.
   - Prediction endpoints accept only features available at prediction timestamp (`T_predict`) to prevent Data Leakage.

---

## Target Code Layout (VS Code)

```text
PMS-master/                                                                      # GitHub repo: project-management-system
  ├── frontend/src/features/
  │   ├── auth/, workspace/, members/, permissions/, invitations/, subscription/   # Dev 1
  │   └── projects/, tasks/, kanban/, workflow/, review/, tracking/, notifications/, ai/  # Dev 2
  ├── backend/app/modules/
  │   ├── auth/, workspace/, member/, permission/, invitation/, subscription/      # Dev 1
  │   └── project/, task/, workflow/, review/, tracking/, notification/, ai/       # Dev 2
  └── database/, mobile/
docs/
  ├── PROJECT-BLUEPRINT.md
  ├── requirements.md, system-architecture.md, database-erd.md, api-contract.md
  ├── ai-research-methodology.md, data-dictionary.md, testing-plan.md, roadmap.md
  ├── team/ (DEV-1-PLATFORM-SAAS.md, DEV-2-PROJECT-AI.md, SHARED-CONTRACT-AND-HANDOFF.md)
  ├── academic/ (01..12)
  └── year-4-capstone/ (01..06)
legacy/                                                                        # Legacy Draftly v1 (master/, tests/, requirements.txt) — also on branch archive/draftly-v1
```
