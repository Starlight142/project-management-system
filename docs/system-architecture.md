# System Architecture Specification (system-architecture.md)

> สถาปัตยกรรมระบบ **AI-Powered Project Management System** ออกแบบตามแนวทาง **Modular Monolith** สำหรับทีมพัฒนา 2 คน (อ้างอิง [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md))

---

## 1. Architectural Style: Modular Monolith

ระบบเลือกใช้ **Modular Monolith** แทน Microservices เพื่อลดความซับซ้อนในการ Deploy, การทดสอบข้ามโมดูล และการใช้ Database Transaction ร่วมกัน ขณะเดียวกันยังคงแบ่งขอบเขตโมดูลภายใน `backend/app/modules/` และ `frontend/src/features/` อย่างชัดเจนเพื่อให้ Dev 1 และ Dev 2 ทำงานขนานกันได้โดยไม่ชนกัน

```mermaid
flowchart TD
    Web["Web Frontend\nReact + Vite + TypeScript\n(Desktop Jira-inspired & Responsive)"]
    Mobile["Future Mobile App\nReact Native + Expo\n(Post-Web Phase)"]
    API["FastAPI Backend (/api/v1)\nAuth, RBAC, Workspace Isolation, Entitlement"]

    subgraph Dev1["Dev 1 Modules: Platform & SaaS"]
        M1["auth / workspace / member\npermission / invitation / subscription"]
    end

    subgraph Dev2["Dev 2 Modules: Project & AI"]
        M2["project / task / workflow / review\ntracking / notification / ai"]
    end

    DB[("PostgreSQL\nSQLAlchemy + Alembic")]
    ML["ML Model Module\npandas + scikit-learn + joblib"]

    Web -->|REST JSON| API
    Mobile -.->|Same REST API| API
    API --> Dev1
    API --> Dev2
    Dev1 -->|Emit Notification Events| M2
    Dev2 -->|Check RBAC & Entitlement| M1
    Dev1 --> DB
    Dev2 --> DB
    M2 --> ML
```

---

## 2. หลักการออกแบบสำคัญ (Core Architectural Principles)

1. **Single API for Web & Future Mobile**: ทั้ง Web Frontend และ Mobile App (React Native + Expo ในอนาคต) ใช้ FastAPI REST API, Authentication และ PostgreSQL ชุดเดียวกัน
2. **Backend-Encapsulated AI**: Frontend ไม่มีสิทธิ์เข้าถึงไฟล์โมเดล (`.joblib`) หรือข้อมูล Training Dataset โดยตรง การทำนายทั้งหมดเรียกผ่าน FastAPI Endpoints (`/api/v1/ai/*`)
3. **Strict Workspace Isolation**: ทุก Entity ภายใต้ Workspace มี `workspace_id` และต้องผ่านการตรวจสิทธิ์สมาชิก (Workspace Membership + Role Permission) ที่ Backend ก่อน Query หรือ Mutate ข้อมูล
4. **Backend-Enforced Entitlement**: การตรวจสอบจำนวน Active Projects, Seat Limits และฟีเจอร์แพ็กเกจ (Free/Plus/Team/Trial) ทำที่ Backend Guard ไม่ใช่การซ่อนปุ่มใน Frontend
5. **Shared Solo & Team Model**: `Solo Workspace` และ `Team Workspace` ใช้ตาราง `workspaces`, `projects`, `tasks`, `workflows` และ `time_logs` ชุดเดียวกัน
6. **Legacy Boundary (`master/`)**: โค้ด Draftly v1 เดิมใน `master/` แยกขาดจากระบบใหม่เพื่อใช้อ้างอิงเท่านั้น

---

## 3. Security, RBAC & Request Pipeline

ทุก Request ที่เข้ามายัง Protected Endpoint ใน FastAPI จะผ่านลำดับการตรวจสอบ:

```text
HTTP Request
  -> [1] Authentication Dependency (Verify JWT / Session -> current_user)
  -> [2] Workspace Scope Guard (Verify user is active WorkspaceMember of workspace_id)
  -> [3] RBAC Permission Guard (Check 6-Role permissions: Platform / Workspace / Project scope)
  -> [4] Subscription Entitlement Guard (Check Trial/Plan status, Project/Seat limits for write actions)
  -> [5] Module Service & SQLAlchemy Transaction (Execute domain logic + Activity Log + Events)
```

---

## 4. ขอบเขตโมดูลและการเชื่อมต่อข้ามทีม (Module Boundaries)

### 4.1 ฝั่ง Frontend (`frontend/src/features/`)
- **Dev 1**: `auth`, `workspace`, `members`, `permissions`, `invitations`, `subscription`
- **Dev 2**: `projects`, `tasks`, `kanban`, `workflow`, `review`, `tracking`, `notifications`, `ai`
- **Shared Frontend Layer**: `components/ui`, `components/layout` (Top Navigation, Left Sidebar, Main Content Shell), `services/` (Axios/Fetch API client), `routes/`, `types/`

### 4.2 ฝั่ง Backend (`backend/app/modules/`)
- **Dev 1**: `auth`, `workspace`, `member`, `permission`, `invitation`, `subscription`
- **Dev 2**: `project`, `task`, `workflow`, `review`, `tracking`, `notification`, `ai` (`dataset`, `preprocessing`, `training`, `evaluation`, `prediction`, `saved_models`)
- **Shared Core Layer**: `app/core/config.py`, `app/core/security.py`, `app/core/permissions.py`, `app/api/v1/router.py`, `app/database/base.py`, `app/database/session.py`

### 4.3 Cross-Module Contracts
- **Notification Event Contract (`Dev 1 -> Dev 2`)**: เมื่อมีเหตุการณ์ฝั่ง Dev 1 (เช่น สร้าง/ตอบรับคำเชิญ, Trial ใกล้หมด, Subscription เปลี่ยนสถานะ) Dev 1 เรียก Event Interface ของ `notification` module เพื่อสร้าง In-App Notification โดยไม่แก้ Logic ภายในของ Dev 2
- **Permission & Entitlement Contract (`Dev 1 -> Dev 2`)**: โมดูล `project`, `task`, `review`, `ai` เรียกใช้ Dependency กลางจาก `core/permissions.py` และ `subscription` entitlement checker ก่อนดำเนินการ

---

## 5. Responsive Web & Future Mobile Strategy

- **Phase 0–5 (Current Scope)**:
  - Desktop UI แบบ Jira-inspired: Top Navigation (Workspace Selector, Search, Create, Notifications, Profile) + Left Sidebar (Dashboard, Projects, My Work, Calendar, Reports, Members, Settings) + Main Content
  - Mobile Browser: Responsive CSS Grid/Flexbox ด้วย Tailwind CSS เพื่อให้จัดการ Task และตรวจงานผ่านเบราว์เซอร์มือถือได้
- **Future Phase (Post-Web)**:
  - พัฒนา `mobile/` ด้วย React Native + Expo + TypeScript โดยเน้นฟีเจอร์หน้างาน (ดู Project, อัปเดต Task, เปลี่ยนสถานะ, คอมเมนต์, บันทึกเวลา, รับ Notification) โดยไม่ต้องยกหน้า Admin Dashboard ทั้งหมดมาใส่
