# 2. Use Case Descriptions — Formal Specifications

> รายละเอียดข้อกำหนด Use Case เชิงโครงสร้าง (Cockburn Style) สำหรับ **AI-Powered Project Management System** สอดคล้องกับ [01-Use-Case-Diagram.md](./01-Use-Case-Diagram.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md)

---

## UC-01: Authentication & Profile Management (Dev 1)
- **Primary Actor**: User (All 6 Roles)
- **Preconditions**: ผู้ใช้เข้าถึงหน้า Web Application
- **Main Flow**:
  1. ผู้ใช้กรอกข้อมูลสมัครสมาชิกหรือเข้าสู่ระบบ
  2. Backend ตรวจสอบข้อมูลและรหัสผ่าน
  3. ระบบออก Token/Session ที่ปลอดภัยและโหลดรายการ Workspace ที่ผู้ใช้สังกัด
- **Postconditions**: ผู้ใช้เข้าสู่ระบบและเห็นเฉพาะ Workspace ที่มีสิทธิ์

## UC-02: Manage Solo & Team Workspaces (Dev 1)
- **Primary Actor**: Workspace Owner, Workspace Admin
- **Main Flow**:
  1. ผู้ใช้เลือกสร้าง Workspace โดยระบุชื่อและประเภท (`SOLO` หรือ `TEAM`)
  2. Backend สร้าง Workspace และผูกผู้สร้างเป็น `Workspace Owner` (พร้อมเริ่มต้น 14-day Team Trial หรือ Free Plan ตามกฎที่ยืนยัน)
  3. ผู้ใช้สลับ Workspace ผ่าน Top Navigation ได้
- **Business Rule**: `SOLO` และ `TEAM` ใช้ Data Model ของ Project, Task, Workflow และ TimeLog ชุดเดียวกัน

## UC-03: Invite & Manage Workspace Members (Dev 1)
- **Primary Actor**: Workspace Owner, Workspace Admin
- **Preconditions**: ผู้เชิญมีสิทธิ์จัดการสมาชิกใน Workspace
- **Main Flow**:
  1. ผู้เชิญสร้าง Invite Link หรือ Invite Code พร้อมระบุบทบาทเริ่มต้น
  2. Backend ตรวจสอบ Seat Limit (`included_members + addon_seats`) ก่อนเปิดใช้งานสมาชิก
  3. ผู้รับคำเชิญกดรับผ่าน `/api/v1/invitations/accept` สถานะเปลี่ยนจาก `PENDING` เป็น `ACCEPTED`
  4. ระบบส่ง Notification Event ไปยังโมดูล Notification ของ Dev 2
- **Alternative Flow**: หากคำเชิญหมดอายุ (`EXPIRED`), ถูกยกเลิก (`REVOKED`) หรือเต็ม Seat Limit ระบบปฏิเสธด้วย `409 Conflict`

## UC-04: Manage Subscription, Trial & Add-on Seats (Dev 1)
- **Primary Actor**: Workspace Owner
- **Main Flow**:
  1. Owner ดูสถานะแพ็กเกจ (`Free`, `Plus`, `Team`), วันหมด Trial 14 วัน, จำนวน Active Projects และ Seats
  2. Owner จำลองการ Upgrade/Downgrade รอบรายเดือน/รายปี หรือเพิ่ม Additional Member
  3. เมื่อ Trial หมดอายุโดยไม่สมัครแพ็กเกจ ระบบปรับเป็น `Free` โดยไม่เรียกเก็บเงินอัตโนมัติและไม่ลบข้อมูลผู้ใช้ (ใช้ Grace Period / Read-only policy)

## UC-06 & UC-07: Manage Projects, Tasks & Workflows (Dev 2)
- **Primary Actor**: Workspace Admin, Project Manager, Member
- **Preconditions**: ผู้ใช้ผ่าน Workspace Isolation และ Backend RBAC Check (`Viewer` ไม่สามารถสร้าง/แก้ไข)
- **Main Flow**:
  1. Project Manager สร้างโปรเจกต์ (Backend ตรวจ Active Project Limit ก่อนสร้าง) และกำหนด Workflow Statuses
  2. ทีมสร้าง Task/Sub-task (เช่น `PROJ-001`), กำหนด Priority, Assignee, Due Date, Estimated Duration และ Dependencies
  3. ทุกการเปลี่ยนสถานะถูกบันทึกลง `task_status_history` และ `activity_logs`

## UC-08: Kanban Board & List View Operations (Dev 2)
- **Primary Actor**: Project Manager, Member, Viewer (Read-only)
- **Main Flow**:
  1. ผู้ใช้ลากวางการ์ดบน Kanban Board (`dnd-kit`) หรือกรอง/เรียงลำดับบน List View (`TanStack Table`)
  2. Backend ตรวจสอบสิทธิ์และ Workflow Transition Rules ก่อนบันทึกสถานะใหม่ลง PostgreSQL

## UC-09: Task Review & Approval (Dev 2)
- **Primary Actor**: Member (ผู้ส่งตรวจ), Project Manager / Designated Reviewer (ผู้ตรวจ)
- **Main Flow**:
  1. ผู้รับผิดชอบแนบลิงก์ส่งมอบงาน (หรือไฟล์หากรองรับ) และเรียก `POST /api/v1/tasks/{id}/submit-review`
  2. ระบบแจ้งเตือน Reviewer ผ่าน In-App Notification
  3. Reviewer บันทึกความเห็นและเลือก `CHANGES_REQUESTED` หรือ `APPROVED`
- **Business Rule**: การ `APPROVED` ไม่เปลี่ยนสถานะ Task เป็น `Done` โดยอัตโนมัติ เว้นแต่ Workflow ของโปรเจกต์นั้นกำหนดไว้

## UC-10 & UC-11: Time Tracking, Notifications & Descriptive Analytics (Dev 2)
- **Primary Actor**: Project Manager, Member, Viewer (ดูรายงาน)
- **Main Flow**:
  1. ผู้ปฏิบัติงานบันทึกชั่วโมงทำงานจริง (`effort_time`) ใน `time_logs` แยกจาก `estimated_duration` และ `actual_lead_time`
  2. ระบบสร้าง In-App Notification เมื่อได้รับมอบหมาย, Mention, ส่งตรวจ/แก้ไข, เปลี่ยนสถานะ/กำหนดส่ง หรือใกล้/เลยกำหนด
  3. หน้า Dashboard และ Reports แสดงสรุปงานค้าง งานล่าช้า เวลาที่ใช้ และคอขวดของ Workflow

## UC-12: AI Time Estimation, Delay Risk & Workflow Recommendation (Dev 2)
- **Primary Actor**: Project Manager, Member
- **Preconditions**: มีโมเดลที่ผ่านการประเมินเทียบ Baseline แล้วบน Backend
- **Main Flow**:
  1. ผู้ใช้ขอดูผลประเมินระยะเวลา (`AI 1`) หรือความเสี่ยงความล่าช้า (`AI 2`) ของ Task
  2. Backend รวบรวมเฉพาะ Feature ณ เวลาทำนาย (`T_predict`) ส่งให้ `scikit-learn` ML Module (ป้องกัน Data Leakage)
  3. ระบบแสดงค่าทำนายเทียบกับ `Estimated Duration` และระดับความเสี่ยงพร้อมปัจจัยประกอบ
  4. Project Manager ดูคำแนะนำปรับปรุง Workflow (`AI 3`) ที่อธิบายเหตุผลจากข้อมูลสถิติจริงในโปรเจกต์
