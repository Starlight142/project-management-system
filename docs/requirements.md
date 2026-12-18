# System Requirements & Scope Specification (requirements.md)

> เอกสารอ้างอิงข้อกำหนดระบบสำหรับ **AI-Powered Project Management System** ปรับปรุงให้สอดคล้องกับ [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md)

---

## 1. ภาพรวมและขอบเขต (Product Vision & Constraints)

- **ลักษณะผลิตภัณฑ์**: Web Application สำหรับบริหารจัดการโปรเจกต์และงานอเนกประสงค์ (General-Purpose Project Management System) แรงบันดาลใจด้านรูปแบบการทำงานจาก Jira แต่มีชื่อ หน้าตา และประสบการณ์ใช้งานเป็นของตนเอง
- **ผู้พัฒนา**: 2 คน (Feature-Based Ownership)
- **กำหนดส่ง**: เดือนตุลาคม **(ปี 2027 เป็นสมมติฐานตามแผนงานปัจจุบัน ต้องยืนยันกับสถาบัน)**
- **แพลตฟอร์ม**: Responsive Web Application (Desktop + Mobile Browser), ไม่มี Desktop App, วางแผนทำ Mobile App (React Native + Expo) ภายหลัง Web เสถียร

---

## 2. ลำดับความสำคัญของฟังก์ชัน (MoSCoW Matrix)

| Priority | หมวดงาน | ขอบเขตที่ต้องส่งมอบ |
| :--- | :--- | :--- |
| **Must Have** | Core Platform | Authentication, Workspace (Solo/Team), Invitation (Invite Link/Code + สถานะ), 6-Role RBAC & Backend Isolation |
| **Must Have** | Core Project Management | Project CRUD, Task & Sub-task (`PROJ-001`), Dependency, Configurable Workflow, Kanban Board (Drag & Drop), List View (Search/Filter/Sort) |
| **Must Have** | Collaboration & Tracking | Basic Review & Approval (แยกจากสถานะ `Done` เว้นแต่ Workflow กำหนด), Comments & Work Updates, In-App Notifications, Activity Log, Time Tracking (`Estimated`, `Lead Time`, `Effort Time`), Descriptive Analytics, Dashboard |
| **Must Have** | SaaS / Subscription | Plans (`Free`, `Plus`, `Team`), 14-day Trial, Monthly/Annual cycles, Active Project & Seat Limit Checks, Additional Member Add-on, Upgrade/Downgrade, Payment Simulation/Sandbox |
| **Research Highlight** | AI Intelligence | AI 1: Task Time Estimation (Regression + Baseline), AI 2: Delay Risk Prediction (Classification + Anti-Leakage), AI 3: Workflow Recommendation (Rule/Analytics-based) |
| **Should Have** | Productivity Extensions | Project/Workflow Templates, Milestones, Timeline/Calendar views, File Attachment Upload (MVP ใช้ External Links ก่อน) |
| **Future / Out-of-Scope** | นอกขอบเขตรอบแรก | Email/Push Notifications, Desktop App, Template Marketplace, Enterprise Integrations, Production Payment Gateway, General AI Chatbot, Fine-tuning LLM, Automation Builder, Automatic Task Assignment, Cross-workspace ML training without consent |

---

## 3. Functional Requirements (FR)

### 3.1 Platform, Workspace & Access Control (Dev 1)
- **FR-01**: ผู้ใช้สามารถสมัครสมาชิก เข้าสู่ระบบ ออกจากระบบ และจัดการโปรไฟล์ได้
- **FR-02**: ผู้ใช้สามารถสร้างและสลับ `Solo Workspace` และ `Team Workspace` ได้โดยใช้โมเดล Project/Task ชุดเดียวกัน
- **FR-03**: เจ้าของหรือผู้ดูแล Workspace สามารถสร้างคำเชิญด้วย Invite Link หรือ Invite Code พร้อมสถานะ (`Pending`, `Accepted`, `Expired`, `Revoked`) และตรวจ Seat Limit ก่อนเปิดใช้งานสมาชิก
- **FR-04**: ระบบบังคับใช้ 6 บทบาทอย่างเคร่งครัดที่ Backend:
  - `Platform Admin` (ระดับแพลตฟอร์ม, แยกจาก Workspace Admin)
  - `Workspace Owner` (เจ้าของ Workspace, จัดการ Subscription และผู้ดูแล)
  - `Workspace Admin` (จัดการสมาชิกและการตั้งค่าตามที่ Owner อนุญาต)
  - `Project Manager` (สิทธิ์ระดับ Project, ไม่ให้สิทธิ์ Workspace Admin อัตโนมัติ)
  - `Member` (ทำงานตาม Task ที่ได้รับมอบหมาย บันทึกเวลา และส่งงานตรวจ)
  - `Viewer` (ดูข้อมูลที่ได้รับอนุญาตแบบอ่านอย่างเดียว)

### 3.2 Project, Task, Workflow & Collaboration (Dev 2)
- **FR-05**: สร้าง แก้ไข Archive โปรเจกต์ และแสดงผลมุมมองข้อมูลชุดเดียวกัน (`Overview`, `Board`, `List`, และตัวเลือก `Timeline`, `Calendar`, `Reports`, `Settings`)
- **FR-06**: สร้าง แก้ไข มอบหมาย Task/Sub-task พร้อม Task Key (เช่น `PROJ-001`), Priority, Assignee, Due Date, Task Type และ Task Dependency
- **FR-07**: กำหนด Workflow Status และลำดับการทำงาน พร้อมรองรับ Drag & Drop บน Kanban Board และ Search/Filter/Sort บน List View
- **FR-08**: ส่ง Task เข้าสู่ Review & Approval, กำหนด Reviewer ตามสิทธิ์, แสดงความคิดเห็น, ส่งกลับแก้ไข (`Changes Requested`) หรืออนุมัติ (`Approved`) โดยไม่เปลี่ยนเป็น `Done` อัตโนมัติเว้นแต่ Workflow กำหนด
- **FR-09**: บันทึก Activity Log, Comments, Work Updates, Time Logs (แยก `Estimated Duration`, `Actual Lead Time`, `Effort Time`) และส่ง In-App Notification เมื่อได้รับมอบหมายงาน, Mention, ส่งตรวจ/ส่งกลับแก้ไข, เปลี่ยนสถานะ/กำหนดส่ง หรือใกล้/เลยกำหนด

### 3.3 SaaS Subscription & Entitlement (Dev 1)
- **FR-10**: จัดการแพ็กเกจ `Free` (1 project, 2 members), `Plus` (100 THB/เดือน, 3 projects, 5 members), `Team` (249 THB/เดือน, 10 projects, 10 members) และ `Business` (TBD) พร้อมรอบรายเดือน/รายปี (ราคาต่อปีเป็นข้อเสนอที่รอการยืนยัน)
- **FR-11**: รองรับทดลองใช้ Team 14 วัน เมื่อหมด Trial ให้ปรับเป็น `Free` โดยไม่เรียกเก็บเงินอัตโนมัติและไม่ลบข้อมูลผู้ใช้ (ใช้ Grace Period และ Read-only/Archive Policy)
- **FR-12**: ตรวจสอบ Active Project Limit และ Seat Limit ที่ Backend ทุกครั้งที่มีการสร้างโปรเจกต์ เชิญสมาชิก หรือเพิ่ม Additional Member พร้อม Payment Simulation และ Payment History

### 3.4 Descriptive Analytics & AI Intelligence (Dev 2)
- **FR-13**: แสดง Descriptive Analytics (เวลาที่ใช้ ความคืบหน้า งานล่าช้า คอขวด) เป็นฐานก่อน AI
- **FR-14**: ทำนาย Lead Time (`AI 1`), จำแนก Delay Risk พร้อมปัจจัยประกอบโดยใช้เฉพาะข้อมูล ณ เวลาทำนาย (`AI 2`), และสร้าง Workflow Recommendations ที่อธิบายเหตุผลจากข้อมูลระบบ (`AI 3`)

---

## 4. Non-Functional Requirements (NFR)

- **NFR-01 Security & Tenant Isolation**: ทุก API ที่เกี่ยวข้องกับ Workspace ต้องตรวจ Authentication, RBAC และขอบเขต Workspace ที่ Backend ทุกครั้ง
- **NFR-02 Data Integrity**: ใช้ Foreign Key, Referential Integrity, Alembic Migrations และจัดเก็บเวลาเป็นมาตรฐาน UTC ก่อนแปลง Time Zone ใน UI
- **NFR-03 AI Validity & Privacy**: ห้าม Data Leakage, แยกข้อมูลจริงและข้อมูลสังเคราะห์ชัดเจน, ต้องมีนโยบายความยินยอมก่อนนำข้อมูลข้าม Workspace มาใช้ฝึกโมเดล
- **NFR-04 Usability & Responsiveness**: หน้าจอ Desktop รองรับการทำงานแบบ Jira-inspired และ Mobile Browser ใช้งานได้ผ่าน Responsive Design

---

## 5. Proposal Alignment (เทียบกับ Proposal เดิม)

| แนวคิดใน Proposal เดิม (Draftly CMS) | แนวทางในระบบใหม่ (AI-Powered PM) |
| :--- | :--- |
| Idea / Content & Content Type | Project / Task / Initiative และ Project/Task Type ที่ผู้ใช้กำหนดเอง |
| Freelancer | Solo Workspace |
| Manager / Production Member | Workspace Owner/Admin หรือ Project Manager / Project Member |
| ตรวจสอบ/อนุมัติชิ้นงาน & ส่งแก้ไข | Task Review & Approval (`Approved` / `Changes Requested`) |
| กำหนดตารางเผยแพร่ | Project Schedule / Milestone / Due Date |
| Data Mining ระดับบุคคลและทีม | Descriptive Analytics และ Machine Learning (Time Estimation & Delay Risk) |

*หมายเหตุ: เอกสาร Proposal ทางการต้องปรับชื่อ วัตถุประสงค์ ขอบเขต และระเบียบวิธีวิจัย ML ให้ตรงกับระบบบริหารโปรเจกต์ทั่วไป*

---

## 6. Open Decisions Register (รายการที่ยังไม่สรุปเป็นข้อกำหนดสุดท้าย)

- **Product/UX**: ชื่อแบรนด์ผลิตภัณฑ์, สิทธิ์เริ่มต้นของ Project Manager, มาตรฐานสถานะ Review ต่อโปรเจกต์, รายการ In-App Notification ใน MVP, อายุ/จำนวนครั้งของ Invite Code, File Upload ใน MVP เทียบกับ External Links, ความครอบคลุมของ Templates/Milestones/Timeline/Calendar, Project Visibility ค่าเริ่มต้น, การนับ `Viewer` เป็น Seat
- **Subscription**: ราคาต่อปีสุดท้ายของ Plus/Team, ราคา Additional Member, เพดานสมาชิกสูงสุด, ขอบเขตฟีเจอร์ช่วง Trial, สิทธิ์ทดลอง 1 ครั้งต่อ Workspace, ระยะ Grace Period, กติกา Proration/Refund
- **AI/Research**: นิยาม `Task Type` และ `Complexity`, กลุ่มตัวอย่างผู้ใช้, Target หลัก (`Lead Time` vs `Effort Time`), นิยาม `Delay Label`, นโยบาย Privacy/Consent, ปริมาณข้อมูลจริงที่เก็บได้
- **Schedule**: ยืนยันปีและวันส่งจริงในเดือนตุลาคม วันสอบ และวันทดสอบกับผู้ใช้
