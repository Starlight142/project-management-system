# 11. แผนการทดสอบและกรณีทดสอบ (Test Plan & Manual Test Cases)

> แผนการทดสอบระบบสำหรับ **AI-Powered Project Management System** ครอบคลุม System Testing 15 ด้าน, AI Evaluation และ User Evaluation ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 14 และ [testing-plan.md](../testing-plan.md)

---

## 1. วัตถุประสงค์และขอบเขตการทดสอบ

1. ยืนยันว่าฟังก์ชัน Core Project Management, Collaboration, RBAC และ Subscription ทำงานถูกต้องตาม Requirement
2. ยืนยัน **Workspace Isolation** และ **Backend-First Security** ข้าม 6 บทบาทผู้ใช้
3. ยืนยันความน่าเชื่อถือของโมเดล Machine Learning เทียบกับ Baseline และปลอด Data Leakage
4. ประเมินความง่ายในการใช้งานและความครบถ้วนของฟังก์ชันกับกลุ่มตัวอย่างผู้ใช้

---

## 2. ตารางกรณีทดสอบหลัก (Manual Test Cases Matrix)

| ID | หมวดทดสอบ | Owner | เงื่อนไขตั้งต้น & ขั้นตอน | ผลลัพธ์ที่คาดหวัง |
| :--- | :--- | :---: | :--- | :--- |
| **TC-01** | Authentication | Dev 1 | สมัครสมาชิก, Login ถูกต้อง และ Login รหัสผ่านผิด | Login สำเร็จได้รับ Token/Session; รหัสผิดคืน `401` |
| **TC-02** | Workspace Isolation | Dev 1 & 2 | สมาชิก Workspace A เรียกดู/แก้ Project หรือ Task ของ Workspace B | Backend ปฏิเสธด้วย `403 Forbidden` |
| **TC-03** | 6-Role RBAC | Dev 1 & 2 | `Project Manager` พยายามแก้ Workspace Settings; `Viewer` พยายามสร้าง/ย้าย Task | ถูกปฏิเสธด้วย `403 Forbidden` ที่ Backend ทุกกรณี |
| **TC-04** | Project & Task CRUD | Dev 2 | สร้าง Project, Task (`PROJ-001`), Sub-task และ Dependency | สร้างสำเร็จ ลำดับ Key ถูกต้อง เก็บประวัติ Activity Log |
| **TC-05** | Workflow & Kanban DnD | Dev 2 | ลาก Task ข้ามคอลัมน์บน Kanban Board แล้ว Refresh หน้าเว็บ | สถานะใหม่ถูกบันทึกใน PostgreSQL และ `task_status_history` |
| **TC-06** | Review & Approval | Dev 2 | ส่ง Task ตรวจ -> Reviewer ส่งกลับ (`CHANGES_REQUESTED`) -> ส่งใหม่ -> `APPROVED` | บันทึกประวัติครบ; `APPROVED` ไม่เปลี่ยนเป็น `Done` เองหาก Workflow ไม่กำหนด |
| **TC-07** | Invitations | Dev 1 | สร้าง Invite Link/Code, ทดสอบกรณี `Pending`, `Accepted`, `Expired`, `Revoked` | ยอมรับเฉพาะคำเชิญที่ยังไม่หมดอายุและไม่เกิน Seat Limit |
| **TC-08** | Notifications | Dev 1 & 2 | มอบหมาย Task, ส่งตรวจ, หรือสร้างคำเชิญ แล้วผู้ใช้อื่นตรวจรายการแจ้งเตือน | ผู้รับที่ถูกต้องเห็นแจ้งเตือนและกด Mark Read ได้; ผู้ใช้อื่นไม่เห็น |
| **TC-09** | Time Tracking | Dev 2 | ตั้ง `Estimated Duration`, ทำงานจริงและบันทึก `TimeLog` | แสดงแยก `Estimated`, `Actual Lead Time` และ `Effort Time` ไม่ปนกัน |
| **TC-10** | Subscription & Limits | Dev 1 | ใช้แพ็กเกจ Free (Limit 1 project / 2 seats) แล้วสร้าง Project ที่ 2 หรือเชิญคนที่ 3 | Backend ปฏิเสธด้วย `409 Conflict` และแจ้งโควตาแพ็กเกจ |
| **TC-11** | 14-Day Trial Expiration | Dev 1 | จำลอง Trial 14 วันหมดอายุเมื่อ Workspace มีข้อมูลเกิน Free Limit | ปรับเป็น `Free`, ไม่เรียกเก็บเงินอัตโนมัติ, ไม่ลบข้อมูลเดิม (เข้าสู่ Grace Period/Read-only) |
| **TC-12** | Upgrade / Downgrade | Dev 1 | Upgrade จาก Free -> Plus เพิ่ม Add-on Seat แล้วตรวจ Payment History | โควตาเพิ่มทันทีและบันทึกประวัติการจำลองชำระเงิน |
| **TC-13** | AI Estimation & Delay Risk | Dev 2 | เรียก `/api/v1/ai/estimate` และ `/delay-risk` พร้อมตรวจ Input payload | คืนค่าทำนาย, ระดับความเสี่ยง และปัจจัยโดยใช้เฉพาะ Feature ณ `T_predict` |
