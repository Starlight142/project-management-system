# 12. Automated Testing & AI Evaluation Report Architecture

> สถาปัตยกรรมการทดสอบอัตโนมัติและการประเมินโมเดล ML สำหรับ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 14)

---

## 1. Automated System Testing Stack (Target Architecture)

| Layer | Tooling | Scope of Automated Tests |
| :--- | :--- | :--- |
| **Backend API & Security** | `pytest` + FastAPI `TestClient` | Auth, Workspace Isolation, 6-Role RBAC, Project/Task CRUD, Workflow Transitions, Review/Approval, Invitations, Notifications, Time Tracking, Subscription Limits & Trial Expiration, Validation (`422`) |
| **Frontend UI** | `Vitest` + React Testing Library | Component rendering, Kanban state handling, Form validation, Role-aware views |
| **Acceptance / API E2E** | `pytest` E2E Scenarios (หรือ Robot Framework API Suite) | Cross-module flows (Dev 1 + Dev 2 integration checkpoints) |
| **AI / ML Verification** | `pytest` + `scikit-learn` evaluation scripts | Anti-Data-Leakage assertions, Chronological split verification, Baseline vs Model metrics (`MAE`, `RMSE`, `R2`, `Precision`, `Recall`, `F1`, `ROC-AUC` / `PR-AUC`) |

---

## 2. Current Status & AI Evaluation Criteria

- **สถานะปัจจุบัน**: อยู่ในระยะวางโครงสร้าง Blueprint และเอกสารออกแบบ (Pre-Implementation — ยังไม่มีชุดทดสอบของระบบใหม่ใน `backend/tests/` จนกว่าจะขึ้นโครง Phase 0–1)
- **เกณฑ์การประเมินผล AI (Phase 3–5)**:
  - ต้องรายงานผลเทียบกับ Baseline (Dummy/Median Regressor และ Baseline Classifier) ทุกครั้ง
  - ต้องตรวจสอบ Data Leakage, Class Imbalance และแยกผลข้อมูลจริงออกจากข้อมูลสังเคราะห์
  - บันทึก `AIModelVersion` และพารามิเตอร์การทดลองลง `model_evaluations` เพื่อความสามารถในการทำซ้ำ (Reproducibility)

---

## 3. Historical Legacy Baseline (`master/` — Draftly v1)

สำหรับซอร์สโค้ดอ้างอิงเดิมของระบบ Draftly Content Production Management System (ก่อนการเปลี่ยนทิศทางสู่ AI-Powered Project Management System):
- Backend Native Test Suite (`master/backend/tests/automated_verification.test.js`): 39/39 passed (Legacy)
- Robot Framework Acceptance Suite (`tests/robot/testcases/`): 28/28 dry-run / acceptance cases (Legacy)

*ชุดทดสอบใน `tests/robot/` และ `master/backend/tests/` ใช้เพื่ออ้างอิงระบบ Draftly v1 เดิมเท่านั้น ไม่ใช่ชุดทดสอบของระบบใหม่*
