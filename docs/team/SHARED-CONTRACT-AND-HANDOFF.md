# Shared Contracts & Cross-Developer Handoff (SHARED-CONTRACT-AND-HANDOFF.md)

> กติกาการประสานงาน ไฟล์ส่วนกลาง และจุดเชื่อมต่อระหว่าง **Developer 1 (Platform & SaaS)** และ **Developer 2 (Project Management & AI)**

---

## 1. ไฟล์ส่วนกลางที่ต้องตกลงและแก้ร่วมกันผ่าน PR เท่านั้น

| Layer | Shared Files | Coordination Rule |
| :--- | :--- | :--- |
| **Backend Core** | `backend/app/core/config.py`, `security.py`, `permissions.py` | ต้องมี Review จากทั้ง Dev 1 และ Dev 2 ก่อน Merge |
| **API & DB Root** | `backend/app/api/v1/router.py`, `backend/app/database/base.py`, `session.py` | ลงทะเบียน Router / Model ใหม่โดยไม่แก้โค้ดโมดูลของอีกฝ่าย |
| **Migrations** | `backend/alembic/versions/*.py` | จองคิวสร้าง Migration ทีละรอบเพื่อป้องกัน Head Conflict และ Review ร่วมกันทุกครั้ง |
| **Frontend Core** | `frontend/src/services/`, `routes/`, `types/`, `components/layout/`, `App.tsx` | ตกลง API Client, Shared Types และ Sidebar/Topbar Shell ร่วมกัน |
| **Docs Contracts** | `docs/api-contract.md`, `docs/database-erd.md`, `docs/PROJECT-DEVELOPMENT-LOG.*` | อัปเดต Contract ใน PR เดียวกันเสมอเมื่อเปลี่ยน Schema หรือ Endpoint |

---

## 2. Cross-Module Service Contracts

### 2.1 Auth, RBAC & Entitlement Contract (Dev 1 Provides -> Dev 2 Consumes)
Dev 1 จัดเตรียม FastAPI Dependencies ใน `app/core/permissions.py` และ `app/modules/subscription/dependencies.py`:
- `get_current_user() -> User`
- `require_workspace_member(workspace_id: UUID) -> WorkspaceMember`
- `require_permission(permission_code: str, project_id: UUID | None = None)`
- `enforce_active_project_limit(workspace_id: UUID)` (เรียกเมื่อ Dev 2 สร้าง Project ใหม่)

### 2.2 Notification Event Contract (Dev 2 Provides -> Dev 1 & Dev 2 Emit)
Dev 2 จัดเตรียม Service Function ใน `app/modules/notification/service.py`:
- `emit_notification_event(db: Session, event: NotificationEvent) -> list[Notification]`
- เหตุการณ์ฝั่ง Dev 1: `INVITATION_CREATED`, `INVITATION_ACCEPTED`, `TRIAL_EXPIRING`, `SUBSCRIPTION_CHANGED`
- เหตุการณ์ฝั่ง Dev 2: `TASK_ASSIGNED`, `MENTIONED`, `REVIEW_SUBMITTED`, `CHANGES_REQUESTED`, `TASK_UPDATED`, `DUE_SOON`, `OVERDUE`

---

## 3. Alembic Migration Protocol (ป้องกัน DB ชนกัน)

1. ก่อนรัน `alembic revision --autogenerate`: ดึง `git pull origin main` (หรือ `develop`) ล่าสุดเสมอ
2. ห้ามแก้ไฟล์ Migration ที่ถูก Merge เข้า `main` แล้ว (ให้สร้าง Revision ใหม่แทน)
3. ตั้งชื่อไฟล์ Revision ให้ระบุโมดูลชัดเจน เช่น `0002_dev1_workspaces_rbac.py`, `0003_dev2_projects_tasks.py`
4. ระบุให้ชัดเจนใน PR ว่าใครเป็นผู้ถือสิทธิ Merge Migration รอบนั้น และให้อีกคน Review ก่อน

---

## 4. Phase-End Integration Checkpoints

| Checkpoint | เวลา | สิ่งที่ Dev 1 และ Dev 2 ต้องทดสอบร่วมกัน |
| :--- | :--- | :--- |
| **Checkpoint 0 (M1)** | จบ Phase 0 | `frontend/` และ `backend/` รันพร้อม PostgreSQL ได้, Alembic initial migration ผ่าน, API Contract ตรงกัน |
| **Checkpoint 1 (M2-M3)** | จบ Phase 1 | User สมัครสมาชิก -> สร้าง Workspace -> สร้าง Project -> ยืนยัน `Viewer`/`Outsider` ถูกปฏิเสธ (`403`) |
| **Checkpoint 2 (M4)** | จบ Phase 2 | เชิญสมาชิกด้วย Invite Code -> มอบหมาย Task -> ย้าย Kanban -> ส่งตรวจ/ส่งแก้ไข -> เห็น Notification & TimeLog |
| **Checkpoint 3 (M5-M6)** | จบ Phase 3 | Trial 14 วันหมด -> ปรับเป็น Free (ไม่ลบ Project) -> ทดสอบ Limit Blocking + ตรวจความพร้อม AI Dataset & Baseline |
| **Checkpoint 4 (M7)** | จบ Phase 4 | เรียก Prediction API จาก Task UI -> แสดง Estimated vs Predicted Lead Time และ Delay Risk พร้อมตรวจสอบ Anti-Leakage |
| **Checkpoint 5 (M8)** | จบ Phase 5 | รัน Full Test Suite (15 System Areas), AI Evaluation Report, User Testing Summary และซ้อม Final Demo |
