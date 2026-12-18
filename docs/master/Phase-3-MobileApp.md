# Phase 3: SaaS Subscription, Analytics, AI Dataset & Future Mobile Strategy

> แผนการดำเนินงาน Phase 3 (มิ.ย. 2027 ตามสมมติฐาน) ครอบคลุม **Milestones M5–M6** และกลยุทธ์ต่อยอด Mobile App หลัง Web เสถียร  
> อ้างอิง [roadmap.md](../roadmap.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.2, 3.5, 9, 10

---

## 1. Phase 3 Deliverables (SaaS, Analytics & Baseline Dataset)

### Developer 1 — Subscription, Trial & Notification UI
- แพ็กเกจ `Free` (1 proj / 2 seats), `Plus` (100 บาท/ด., 3 proj / 5 seats), `Team` (249 บาท/ด., 10 proj / 10 seats), `Business` (TBD) พร้อมรอบรายเดือน/รายปี (ราคารายปียังต้องยืนยัน)
- Additional Member Add-on (20 บาท/คน/ด. ตามข้อเสนอ) และ Backend Entitlement Guard
- 14-day Team Trial (แจ้งเตือนก่อนหมด, ปรับเป็น `Free` เมื่อหมดโดยไม่เก็บเงินอัตโนมัติและไม่ลบข้อมูลเดิม)
- Payment Simulation / Sandbox, Payment History และ In-App Notification UI

### Developer 2 — Descriptive Analytics & AI Dataset Pipeline
- Descriptive Analytics API (สรุปเวลา, งานค้าง, งานล่าช้า, คอขวด Workflow)
- AI Dataset Pipeline (เป้าหมายวางแผน 300–500 Task Records, ตรวจ Missing/Outliers, แยกข้อมูลจริง vs สังเคราะห์)
- สร้าง **Baseline Models** (Median/Dummy Regressor และ Baseline Classifier)

---

## 2. Future Phase: Mobile Application Strategy (React Native + Expo)

- **Timing**: พัฒนาภายหลัง Web Application เสร็จและเสถียร (ระหว่างนี้รองรับ Mobile Browser ด้วย Responsive Design ก่อน)
- **Technology**: React Native + Expo + TypeScript ใน `mobile/`
- **Scope**: ใช้ FastAPI REST API, Auth และ PostgreSQL ชุดเดียวกับ Web โดยเน้นดูโปรเจกต์ อัปเดต Task เปลี่ยนสถานะ แสดงความคิดเห็น บันทึกเวลา และรับ Notification (ไม่ยกหน้า Admin/Billing ทั้งหมดมาใส่)
