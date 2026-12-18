# Developer 1 Guide: Platform, Workspace, RBAC & SaaS (DEV-1-PLATFORM-SAAS.md)

> คู่มือปฏิบัติงานเฉพาะสำหรับ **Developer 1 (Platform & SaaS)** ในทีมพัฒนา 2 คน  
> อ่านควบคู่กับ [AGENTS.md](../../AGENTS.md), [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) และ [SHARED-CONTRACT-AND-HANDOFF.md](./SHARED-CONTRACT-AND-HANDOFF.md)

---

## 1. ขอบเขตที่ Developer 1 เป็นเจ้าของ 100%

### 1.1 โฟลเดอร์และโมดูล
- **Frontend (`frontend/src/features/`)**: `auth/`, `workspace/`, `members/`, `permissions/`, `invitations/`, `subscription/`
- **Frontend Pages/UI**: Login / Register, User Profile, Workspace Selector & Settings, Member Management UI, Role & Permission UI, Subscription & Billing UI, Platform Admin / Package Management UI
- **Backend (`backend/app/modules/`)**: `auth/`, `workspace/`, `member/`, `permission/`, `invitation/`, `subscription/`

### 1.2 Database Entities ที่รับผิดชอบ
- `users`, `workspaces`, `workspace_members`, `roles`, `permissions`, `role_permissions`, `invitations`
- `plans`, `plan_prices`, `plan_entitlements`, `subscriptions`, `subscription_items`, `trials`, `invoices`, `payments`, `usage_records`

### 1.3 REST API Endpoints ที่รับผิดชอบ
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/workspaces`, `POST /api/v1/workspaces`
- `GET /api/v1/workspaces/{id}/members`
- `POST /api/v1/workspaces/{id}/invitations`, `POST /api/v1/invitations/accept`
- `GET /api/v1/subscriptions/current`, `POST /api/v1/subscriptions/upgrade`, `GET /api/v1/subscriptions/invoices`

---

## 2. แผนงานรายเฟส (Phase 0 – Phase 5 Checklist for Dev 1)

### Phase 0: Research, Design & Bootstrap (M1)
- [ ] ออกแบบ UI/UX สำหรับ Auth, Workspace Selector, Members, Settings และ Billing (Desktop + Responsive)
- [ ] ร่วมจัดทำ `docs/requirements.md`, `docs/database-erd.md` และ `docs/api-contract.md` กับ Dev 2
- [ ] วาง Auth strategy กลาง (JWT หรือ Session-based Auth เลือกแนวทางเดียว) และ Pydantic error format

### Phase 1: Foundation & Base Modules (M2, M3)
- [ ] พัฒนา Auth API & UI (Register, Login, Logout, User Profile) — Branch `feature/auth-register`
- [ ] พัฒนา Workspace API & UI รองรับ `SOLO` และ `TEAM` บน Schema เดียวกัน — Branch `feature/workspace-management`
- [ ] พัฒนา 6-Role RBAC (`Platform Admin`, `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member`, `Viewer`) และ `core/permissions.py`
- [ ] ยืนยันว่า `Project Manager` เป็นสิทธิ์ระดับ Project ไม่ให้สิทธิ์ `Workspace Admin` อัตโนมัติ

### Phase 2: Permissions & Invitations (M4)
- [ ] เชื่อมต่อ Workspace & Permission Guard ให้โมดูลของ Dev 2 เรียกใช้ได้ (`require_workspace_member`, `require_permission`)
- [ ] พัฒนา Invitation Flow (Invite Link / Invite Code, สถานะ `PENDING`/`ACCEPTED`/`EXPIRED`/`REVOKED`, ตรวจ Seat Limit ก่อนเปิดใช้)
- [ ] ส่งเหตุการณ์ `INVITATION_CREATED` และ `INVITATION_ACCEPTED` เข้าสู่ `notification` module ของ Dev 2 ตาม Contract

### Phase 3: SaaS Subscription, Trial & Notification UI (M5, M6)
- [ ] พัฒนา Plans (`Free`, `Plus`, `Team`, `Business` TBD), Monthly/Annual cycles และ Additional Member Add-on logic
- [ ] พัฒนา 14-day Team Trial (แจ้งเตือนก่อนหมด, ปรับเป็น `Free` เมื่อหมดโดยไม่เก็บเงินอัตโนมัติและไม่ลบข้อมูลเดิม)
- [ ] พัฒนา Entitlement Enforcement Guard (`check_project_limit`, `check_seat_limit`) ที่ Backend
- [ ] พัฒนา Payment Simulation / Sandbox และ Payment History UI
- [ ] พัฒนา In-App Notification UI ร่วมกับ API ของ Dev 2 + ส่งเหตุการณ์ `TRIAL_EXPIRING` และ `SUBSCRIPTION_CHANGED`

### Phase 4: AI Dashboard Support & Data Quality (M7)
- [ ] ช่วยสร้างหน้าจอแสดงผล AI Visualization (หรือ Dashboard integration) ตามโครง UI กลาง
- [ ] ช่วยตรวจสอบ Data Quality และความสอดคล้องของข้อมูล (User/Workspace/Role integrity) ที่ส่งเข้า AI Dataset

### Phase 5: Testing, Polish & Final Delivery (M8)
- [ ] เขียนและรัน Permission Tests, Workspace Isolation Tests, Invitation Expiry Tests, Subscription Limit & Trial Tests
- [ ] ดำเนินการ UX / Usability Testing กับกลุ่มตัวอย่างและปรับแก้ UI
- [ ] เตรียม Demo และเอกสารในส่วน Platform & SaaS

---

## 3. สิ่งที่ต้องส่งมอบให้ Dev 2 และข้อควรระวัง

1. **Dependencies ที่ Dev 2 ต้องใช้**: `get_current_user`, `get_current_workspace_member`, `require_permission(...)`, `check_active_project_entitlement(...)`
2. **Notification Events**: เรียกผ่าน Interface ของ Dev 2 ใน `backend/app/modules/notification/` ห้ามเขียน SQL แทรกลงตาราง `notifications` โดยตรง
3. **ห้ามแก้โค้ดของ Dev 2 โดยพลการ**: ไม่แก้ไขไฟล์ใน `modules/{project,task,workflow,review,tracking,notification,ai}` หากจำเป็นต้องปรับ Contract ให้คุยกันและทำผ่าน PR

---

## 4. Prompt สำเร็จรูปสำหรับ AI ในเครื่องของ Dev 1

คัดลอกข้อความด้านล่างไปใช้เมื่อเปิด AI Coding Assistant ในเครื่องของ Developer 1:

```markdown
I am Developer 1 (Platform & SaaS) working on the AI-Powered Project Management System.
Read `AGENTS.md`, `AI-MEMORY.md`, `docs/team/DEV-1-PLATFORM-SAAS.md`, and `docs/team/SHARED-CONTRACT-AND-HANDOFF.md` first.

My strict ownership scope:
- Frontend: `frontend/src/features/{auth,workspace,members,permissions,invitations,subscription}`
- Backend: `backend/app/modules/{auth,workspace,member,permission,invitation,subscription}`

Rules you MUST obey:
1. Do NOT modify Dev 2 modules (`project`, `task`, `workflow`, `review`, `tracking`, `notification`, `ai`) unless coordinating a documented contract PR.
2. NEVER touch `PROJECT-HANDOVER.md` or mix new code into `master/` (legacy reference only).
3. Enforce all Workspace Isolation, 6-Role RBAC, and Subscription Entitlement checks in the FastAPI backend.
4. No decorative emojis. Record completed changes in `docs/PROJECT-DEVELOPMENT-LOG.md` and `.html`.
5. Build one module at a time, write pytest/frontend tests for it, and wait for verification before moving to the next module.
```
