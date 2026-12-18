# Testing & Evaluation Plan (testing-plan.md)

> แผนการทดสอบระบบและการประเมินผลสำหรับ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md) Section 14)

---

## 1. Test Strategy Overview

การทดสอบแบ่งเป็น 3 ระดับหลักเพื่อให้ครอบคลุมทั้งความถูกต้องเชิงวิศวกรรม ความปลอดภัย Multi-tenant และความน่าเชื่อถือเชิงวิชาการของ Machine Learning:

1. **System & Integration Testing** (`pytest` + FastAPI TestClient, Frontend tests, End-to-End validation)
2. **AI / ML Model Evaluation** (Baseline comparison, Time-aware splits, Anti-Leakage audit)
3. **User & Usability Evaluation** (การทดสอบกับกลุ่มตัวอย่างและวิเคราะห์ผลอย่างเป็นระบบ)

---

## 2. System Testing Coverage Matrix (15 Required Areas)

| # | Test Area | Primary Owner | Key Verification Scenarios |
| :---: | :--- | :---: | :--- |
| 1 | **Authentication Tests** | Dev 1 | Register, Login, Invalid Credentials, Expired/Invalid Token rejection |
| 2 | **Workspace Isolation Tests** | Dev 1 & Dev 2 | สมาชิก Workspace A ไม่สามารถอ่าน/แก้ไข Project, Task, TimeLog หรือ Notification ของ Workspace B (`403 Forbidden`) |
| 3 | **Role & Permission Tests** | Dev 1 & Dev 2 | ตรวจ 6 Roles (`Platform Admin`, `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member`, `Viewer`); `Project Manager` ไม่ได้สิทธิ์ `Workspace Admin`; `Viewer` ถูกปฏิเสธการแก้ไข |
| 4 | **Project / Task CRUD Tests** | Dev 2 | สร้าง/แก้ไข/Archive Project, Task, Sub-task, Dependency และ Auto-key (`PROJ-001`) |
| 5 | **Workflow Transition Tests** | Dev 2 | เปลี่ยนสถานะตามกฎ Workflow ที่กำหนดและปฏิเสธ Transition ที่ไม่ถูกต้อง |
| 6 | **Review / Approval / Changes Requested Tests** | Dev 2 | ส่งตรวจ, บันทึกความเห็น, ส่งกลับแก้ไข, อนุมัติ โดยตรวจว่า `APPROVED` ไม่เปลี่ยนเป็น `Done` เองเว้นแต่ Workflow กำหนด |
| 7 | **Invitation Expiry / Acceptance Tests** | Dev 1 | สถานะ `Pending`, `Accepted`, `Expired`, `Revoked` และปฏิเสธเมื่อเกิน Seat Limit |
| 8 | **Notification Event Creation / Read Status Tests** | Dev 2 | สร้าง Notification จากงาน/Review/Event ของ Dev 1 และอัปเดตสถานะอ่านแล้ว |
| 9 | **Notification Permission / Isolation Tests** | Dev 2 | ผู้ใช้เห็นเฉพาะ Notification ของตนเองใน Workspace ที่สังกัด |
| 10 | **Drag & Drop State Persistence** | Dev 2 | ย้ายการ์ดบน Kanban แล้วสถานะถูกบันทึกใน PostgreSQL และคงอยู่หลัง Refresh |
| 11 | **Time Tracking Tests** | Dev 2 | บันทึก `effort_time` และแยกจาก `estimated_duration` และ `actual_lead_time` ได้ถูกต้อง |
| 12 | **Subscription Limit Tests** | Dev 1 | บังคับ Active Project Limit และ Seat Limit ที่ Backend (Free: 1 proj/2 seats, Plus: 3/5, Team: 10/10) |
| 13 | **Trial Expiration Tests** | Dev 1 | หมด Trial 14 วันแล้วปรับเป็น Free โดยไม่เก็บเงินอัตโนมัติและไม่ลบข้อมูลเดิม |
| 14 | **Upgrade / Downgrade Tests** | Dev 1 | เปลี่ยนแพ็กเกจ เพิ่ม/ลด Additional Member และตรวจพฤติกรรมเมื่อเกิน Limit (Grace Period / Read-only) |
| 15 | **API Validation & Error Handling** | Dev 1 & Dev 2 | ตรวจ Pydantic validation (`422`), missing resources (`404`), conflict (`409`) |

---

## 3. AI Evaluation Protocol (Dev 2 + Data Quality Support from Dev 1)

- **Baseline First**: รายงานผล Dummy/Median Baseline (Regression) และ Baseline Classifier (Classification) เคียงข้างโมเดลจริงทุกครั้ง
- **Regression Metrics**: `MAE`, `RMSE`, `R-squared (R2)`
- **Classification Metrics**: `Precision`, `Recall`, `F1-score`, `ROC-AUC` / `PR-AUC`
- **Leakage & Imbalance Audit**:
  - ตรวจสอบว่าไม่มี Post-prediction features อยู่ใน Feature matrix
  - รายงานสัดส่วน Class Imbalance และข้อจำกัดของ Dataset
  - แยกผลลัพธ์ของข้อมูลจริงออกจากข้อมูลสังเคราะห์อย่างชัดเจน
  - บันทึก `AIModelVersion` และ Hyperparameters ใน `model_evaluations`

---

## 4. User & Usability Evaluation

- ทดลองใช้งานกับกลุ่มตัวอย่างที่สอดคล้องกับกลุ่มเป้าหมายที่กำหนดใน Open Decisions
- ประเมินความง่ายในการใช้งาน (Usability) ความถูกต้อง และความครบถ้วนของฟังก์ชัน
- เก็บข้อเสนอแนะเชิงคุณภาพและสรุปผลเพื่อปรับปรุง UI
- **ข้อกำหนดด้านการอ้างอิงผล**: หากต้องการพิสูจน์ว่าคำแนะนำจาก AI ช่วยลดเวลาการทำงานได้จริง ต้องออกแบบการทดลองเปรียบเทียบกลุ่มควบคุม/ก่อน-หลังอย่างเหมาะสม ไม่สรุปจากความพึงพอใจเพียงอย่างเดียว

---

## 5. Definition of Done (DoD)

1. ผ่าน Acceptance Criteria ของโมดูลนั้น
2. ตรวจสอบสิทธิ์และขอบเขต Workspace ที่ FastAPI Backend แล้ว
3. จัดการ Error Case พื้นฐานครบถ้วน
4. มี Unit / Integration Test ผ่านตามระดับความเหมาะสม
5. Frontend/Backend ใช้ API Contract และ Pydantic Schema ตรงกัน
6. อัปเดตเอกสารที่เกี่ยวข้อง และบันทึกใน Development Log ทั้ง 2 ไฟล์
7. ผ่าน Code Review จากเพื่อนร่วมทีมก่อน Merge เข้า Branch หลัก
