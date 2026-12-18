# Test Infrastructure: AI-Powered Project Management System

> โครงสร้างระบบทดสอบสำหรับ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 14 และ [testing-plan.md](../testing-plan.md))

---

## 1. Test Philosophy

- **Backend-First Security Proof**: ทุกชุดทดสอบต้องยืนยันการตรวจ Authentication, 6-Role RBAC, Workspace Isolation และ Subscription Entitlement ที่ FastAPI Backend
- **Evidence-Driven AI Evaluation**: ทดสอบเปรียบเทียบกับ Baseline และตรวจ Anti-Data-Leakage แบบอัตโนมัติ
- **Incremental Gate**: ทดสอบจบทีละโมดูลก่อน Merge ผ่าน Pull Request (Dev 1 และ Dev 2 ตรวจข้ามโมดูล)

---

## 2. Target Test Stack

| Subsystem | Runner / Libraries | Location | Focus |
| :--- | :--- | :--- | :--- |
| **Backend API** | `pytest` + FastAPI `TestClient` + PostgreSQL test DB | `backend/tests/` | Auth, Workspace Isolation, RBAC, CRUD, Workflow, Review, Invitations, Notifications, TimeLog, Subscription Limits, Trial |
| **Frontend Web** | `Vitest` + React Testing Library | `frontend/src/__tests__/` | Components, Kanban state, Form validation, Role-aware UI |
| **ML Pipeline** | `pytest` + `scikit-learn` evaluation runner | `backend/app/modules/ai/evaluation/` | Chronological split, No post-prediction features, Baseline vs Candidate metrics |

---

## 3. Legacy Reference (`master/` — Draftly v1)

ชุดทดสอบเดิมของระบบ Draftly v1 ยังเก็บไว้ในฐานะ Legacy Reference เท่านั้น:
- Backend Native Tests (`master/backend/tests/automated_verification.test.js`): `npm test --prefix master/backend`
- Robot Framework Suite (`tests/robot/testcases/`): 28 legacy test cases สำหรับ Express/MongoDB
