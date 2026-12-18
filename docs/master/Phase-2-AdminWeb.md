# Phase 2: Core Project Management & Collaboration

> แผนการดำเนินงาน Phase 2 (เม.ย. – พ.ค. 2027 ตามสมมติฐาน) ครอบคลุม **Milestone M4** ของ **AI-Powered Project Management System**  
> อ้างอิง [roadmap.md](../roadmap.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.1, 2.3, 11

---

## 1. Deliverables แยกตามผู้พัฒนา

### Developer 1 — Permissions & Invitations Integration
- เชื่อม Workspace และ Permission Guard เข้ากับโมดูลของ Dev 2
- ระบบ Invitation ด้วย Invite Link / Invite Code พร้อมสถานะ (`PENDING`, `ACCEPTED`, `EXPIRED`, `REVOKED`) และตรวจ Seat Limit ก่อนเปิดใช้งาน
- ส่ง Notification Event (`INVITATION_CREATED`, `INVITATION_ACCEPTED`) เข้า `notification` Service ของ Dev 2 ตาม Contract

### Developer 2 — Tasks, Kanban, Workflow, Review & Time Tracking
- Task & Sub-task (`PROJ-001`), Task Dependencies, Configurable Workflow และ `task_status_history`
- Kanban Board (Drag & Drop ด้วย `dnd-kit`) และ List View (Search/Filter/Sort ด้วย `TanStack Table`)
- Review & Approval (ส่งตรวจ, คอมเมนต์, `CHANGES_REQUESTED`, `APPROVED` โดยแยกจากสถานะ `Done`)
- Comments / Work Updates, Activity Log และ Time Tracking (แยก `Estimated`, `Actual Lead Time`, `Effort Time`)
- In-App Notification Service และ Shared Event Contract

---

## 2. Verification Gate (Checkpoint 2)
- Kanban Drag & Drop บันทึกสถานะลง PostgreSQL และคงอยู่หลัง Refresh
- ส่ง Task ตรวจ -> ส่งกลับแก้ไข -> อนุมัติ -> เห็น Notification และ TimeLog ครบถ้วน
- **เริ่มเก็บข้อมูลสำหรับ Dataset AI ทันทีเมื่อ Phase 2 ใช้งานได้**
