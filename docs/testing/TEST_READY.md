# Test Readiness Attestation (TEST_READY.md)

> สถานะความพร้อมด้านการทดสอบของ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) และ [testing-plan.md](../testing-plan.md))

---

## 1. Current Status: Pre-Implementation (Blueprint Ready)

- **ระบบใหม่ (`frontend/`, `backend/`, `database/`)**: อยู่ในระยะวางโครงสร้างเอกสาร Blueprint, ERD, API Contract และแผนงาน Phase 0 – Phase 5 ยังไม่ได้สร้างซอร์สโค้ดและชุดทดสอบจริง
- **เกณฑ์การผ่านแต่ละ Milestone (M1 – M8)**:
  - `M1` (Phase 0): `frontend/` (Vite) และ `backend/` (FastAPI + PostgreSQL + Alembic) รันได้และผ่าน Smoke Test
  - `M2-M3` (Phase 1): Auth, Workspace, 6-Role RBAC, Workspace Isolation และ Project CRUD Tests ผ่าน
  - `M4` (Phase 2): Invitation, Task, Workflow Transition, Kanban Persistence, Review/Approval, Notification และ Time Tracking Tests ผ่าน
  - `M5-M6` (Phase 3): Subscription Limit, 14-Day Trial Expiration, Upgrade/Downgrade Tests และ Baseline Model Metrics ผ่าน
  - `M7` (Phase 4): ML Evaluation (MAE/RMSE/R2, Precision/Recall/F1/AUC) และ Anti-Data-Leakage Tests ผ่าน
  - `M8` (Phase 5): Full System Tests (15 areas) และ User Evaluation สรุปผลสมบูรณ์

---

## 2. Historical Legacy Baseline (`master/` — Draftly v1)

บันทึกผลทดสอบครั้งล่าสุดของระบบ Draftly v1 เดิม (Express/MongoDB/Next.js/React Native) ก่อนการ Pivot:
- `npm test --prefix master/backend`: 39/39 passed (Legacy)
- `npm run lint --prefix master/admin-web`: 0 errors (Legacy)
- `npm run build --prefix master/admin-web`: 10/10 static routes (Legacy)
- `tests/robot/testcases/`: 28/28 dry-run / acceptance cases (Legacy)

*ชุดทดสอบดังกล่าวใช้อ้างอิงระบบ Draftly v1 ใน `master/` เท่านั้น*
