# Developer 2 Guide: Project Management, Collaboration & AI (DEV-2-PROJECT-AI.md)

> คู่มือปฏิบัติงานเฉพาะสำหรับ **Developer 2 (Project Management & AI)** ในทีมพัฒนา 2 คน  
> อ่านควบคู่กับ [AGENTS.md](../../AGENTS.md), [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) และ [SHARED-CONTRACT-AND-HANDOFF.md](./SHARED-CONTRACT-AND-HANDOFF.md)

---

## 1. ขอบเขตที่ Developer 2 เป็นเจ้าของ 100%

### 1.1 โฟลเดอร์และโมดูล
- **Frontend (`frontend/src/features/`)**: `projects/`, `tasks/`, `kanban/`, `workflow/`, `review/`, `tracking/`, `notifications/`, `ai/` (และ `template/` หากทำ Should Have)
- **Frontend Pages/UI**: Project Dashboard, Project Overview/Board/List/(Timeline/Calendar/Reports/Settings), Task & Sub-task UI, Task Detail Drawer, Kanban Drag & Drop (`dnd-kit`), Review & Approval UI, Time Tracking UI, Reports & AI Analytics Dashboard (`Recharts`)
- **Backend (`backend/app/modules/`)**: `project/`, `task/`, `workflow/`, `review/`, `tracking/`, `notification/`, `ai/` (`dataset/`, `preprocessing/`, `training/`, `evaluation/`, `prediction/`, `saved_models/`)

### 1.2 Database Entities ที่รับผิดชอบ
- `projects`, `project_members`, `workflows`, `workflow_statuses`, `tasks`, `task_dependencies`, `task_status_history`
- `comments`, `task_reviews`, `task_attachments`, `activity_logs`, `time_logs`, `notifications`, `project_milestones`, `project_templates`
- `dataset_records`, `ai_model_versions`, `model_evaluations`, `ai_predictions`

### 1.3 REST API Endpoints ที่รับผิดชอบ
- `POST /api/v1/projects`, `GET /api/v1/projects`
- `POST /api/v1/tasks`, `PATCH /api/v1/tasks/{id}`
- `POST /api/v1/tasks/{id}/submit-review`, `POST /api/v1/tasks/{id}/reviews`
- `POST /api/v1/tasks/{id}/attachments`, `POST /api/v1/tasks/{id}/time-logs`
- `GET /api/v1/notifications`, `PATCH /api/v1/notifications/{id}/read`
- `POST /api/v1/ai/estimate`, `POST /api/v1/ai/delay-risk`, `GET /api/v1/ai/recommendations`

---

## 2. แผนงานรายเฟส (Phase 0 – Phase 5 Checklist for Dev 2)

### Phase 0: Research, Design & Bootstrap (M1)
- [ ] ออกแบบ UI/UX สำหรับ Dashboard, Project Views (Board/List), Task Card (`PROJ-001`) และ Task Detail Drawer
- [ ] ขึ้นโครง `backend/` (FastAPI + SQLAlchemy + Alembic + PostgreSQL Docker + Swagger UI) และ `frontend/` (React + Vite + TS) ให้รันได้
- [ ] ร่วมจัดทำ `docs/database-erd.md` และ `docs/api-contract.md` กับ Dev 1

### Phase 1: Project Base & Auth Integration (M2, M3)
- [ ] พัฒนา Project CRUD (`project_key`, `visibility`, archive) และเชื่อม `check_active_project_entitlement` จาก Dev 1
- [ ] สร้างหน้า Project Overview และโครงมุมมองที่ใช้ข้อมูลชุดเดียวกัน

### Phase 2: Core PM, Review, Notification & Time Tracking (M4)
- [ ] พัฒนา Task / Sub-task (`PROJ-001`), Task Dependency, Configurable Workflow และ `task_status_history`
- [ ] พัฒนา Kanban Board พร้อม Drag & Drop (`dnd-kit`) และ List View (Search/Filter/Sort ด้วย TanStack Table)
- [ ] พัฒนา Review & Approval (ส่งตรวจ, คอมเมนต์, `CHANGES_REQUESTED`, `APPROVED` โดยไม่เปลี่ยนเป็น `Done` เองเว้นแต่ Workflow กำหนด)
- [ ] พัฒนา Activity Log, Comments/Mentions, Time Tracking (แยก `estimated_duration`, `actual_lead_time`, `effort_time`)
- [ ] พัฒนา `notification` Service + Shared Event Contract เพื่อรับ Event ทั้งจาก Project/Task/Review และจากโมดูลของ Dev 1

### Phase 3: Descriptive Analytics & AI Dataset Pipeline (M5, M6)
- [ ] พัฒนา Descriptive Analytics API (สรุปเวลา งานค้าง งานล่าช้า คอขวด) เป็นฐานก่อน AI
- [ ] เริ่มเก็บ Dataset ทันทีที่ Task & Time Tracking ใช้งานได้ (เป้าหมายวางแผน 300–500 records พร้อม snapshot ณ เวลาทำนาย)
- [ ] สร้าง Baseline Models (Median/Dummy Regressor และ Baseline Classifier) และ Pipeline ตรวจ Missing Values / Outliers / Real vs Synthetic Flag

### Phase 4: AI Intelligence & Web Integration (M7)
- [ ] ทดลองและประเมินโมเดล Regression (`Linear`, `Random Forest`, `Gradient Boosting` -> MAE, RMSE, R2) และ Classification (`Logistic`, `Random Forest` -> Precision, Recall, F1, ROC-AUC/PR-AUC)
- [ ] ตรวจสอบ Anti-Data-Leakage (Time-aware split, ห้ามใช้ข้อมูลหลัง `T_predict`) และบันทึกผลใน `model_evaluations`
- [ ] พัฒนา AI 3: Workflow Recommendation วิเคราะห์คอขวดจากข้อมูลระบบพร้อมคำอธิบายเหตุผล
- [ ] เชื่อม `/api/v1/ai/{estimate,delay-risk,recommendations}` กับหน้าเว็บ

### Phase 5: Evaluation, Integration Testing & Delivery (M8)
- [ ] สรุป AI Model Evaluation Report (รวมถึงข้อจำกัด Dataset และผลเทียบ Baseline อย่างตรงไปตรงมา)
- [ ] รัน Integration Tests ร่วมกับ Dev 1 (Workspace Isolation, RBAC, Kanban Persistence, Review, Notification, Time Tracking)
- [ ] เตรียม Deployment, รายงาน และ Final Demo

---

## 3. กฎสำคัญของฝั่ง Dev 2

1. **เรียก Guard ของ Dev 1 ทุก Endpoint**: ห้ามข้ามการตรวจ Workspace Membership, 6-Role RBAC (`Viewer` ห้ามแก้ไข) และ Active Project Entitlement
2. **ห้ามแก้โค้ดของ Dev 1 โดยพลการ**: ไม่แก้ไขไฟล์ใน `modules/{auth,workspace,member,permission,invitation,subscription}`
3. **ห้ามปล่อยข้อมูลรั่วไหล (AI Anti-Data-Leakage)**: ห้ามใช้ `completed_at`, `effort_time` รวมหลังจบงาน หรือข้อมูลสถานะในอนาคตมาเป็น Feature ทำนาย
4. **Backend-Only ML Access**: Frontend เรียกใช้โมเดลผ่าน FastAPI Endpoint เท่านั้น ห้ามโหลดไฟล์ `.joblib` ฝั่ง Client

---

## 4. Prompt สำเร็จรูปสำหรับ AI ในเครื่องของ Dev 2

คัดลอกข้อความด้านล่างไปใช้เมื่อเปิด AI Coding Assistant ในเครื่องของ Developer 2:

```markdown
I am Developer 2 (Project Management & AI) working on the AI-Powered Project Management System.
Read `AGENTS.md`, `AI-MEMORY.md`, `docs/team/DEV-2-PROJECT-AI.md`, `docs/ai-research-methodology.md`, and `docs/team/SHARED-CONTRACT-AND-HANDOFF.md` first.

My strict ownership scope:
- Frontend: `frontend/src/features/{projects,tasks,kanban,workflow,review,tracking,notifications,ai}`
- Backend: `backend/app/modules/{project,task,workflow,review,tracking,notification,ai}`

Rules you MUST obey:
1. Do NOT modify Dev 1 modules (`auth`, `workspace`, `member`, `permission`, `invitation`, `subscription`) unless coordinating a documented contract PR.
2. NEVER touch `PROJECT-HANDOVER.md` or mix new code into `master/` (legacy reference only).
3. Call Dev 1's workspace/RBAC/entitlement dependencies on every Project, Task, Review, TimeLog, Notification, and AI endpoint.
4. Keep `Estimated Duration`, `Actual Lead Time`, and `Effort Time` strictly separate; enforce anti-data-leakage (only pre-prediction features); always compare ML models against baselines.
5. No decorative emojis. Record completed changes in `docs/PROJECT-DEVELOPMENT-LOG.md` and `.html`.
6. Build one module at a time and verify with tests before moving on.
```
