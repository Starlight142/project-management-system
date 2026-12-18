# AI-Powered Project Management System

> **โครงงานปริญญาตรีระบบบริหารจัดการโปรเจกต์และงานอเนกประสงค์พร้อมระบบ SaaS และงานวิจัย Machine Learning**  
> **GitHub Repository**: `project-management-system` | **โฟลเดอร์ระบบใหม่**: `PMS-master/`  
> รูปแบบผลิตภัณฑ์: Jira-inspired Responsive Web Application (พัฒนาโดยทีม 2 คน) พร้อมแผนต่อยอด Mobile App (React Native + Expo) ในระยะถัดไป

---

## 1. ภาพรวมของระบบ (System Overview)

ระบบบริหารจัดการโปรเจกต์และงานอเนกประสงค์ (**General-Purpose Project Management System**) ที่รองรับทั้งการทำงานคนเดียว (**Solo Workspace**) และการทำงานร่วมกันเป็นทีม (**Team Workspace**) โดยใช้โมเดลข้อมูลชุดเดียวกัน ออกแบบแนวทางการทำงานบนเว็บเบราว์เซอร์แบบ Jira-inspired (Project, Task/Sub-task, Workflow, Kanban Board, List View, Review & Approval, Time Tracking, Activity Log และ Descriptive Analytics) แต่มีอัตลักษณ์และประสบการณ์ใช้งานเป็นของตนเอง

ระบบขับเคลื่อนด้วย **3 เสาหลัก**:
1. **Core Project Management**: จัดการ Workspace, Project, Task (`PROJ-001`), Workflow, Kanban Drag & Drop, List, Review/Approval, In-App Notifications, Time Tracking และ Analytics
2. **SaaS Subscription & Entitlement**: แพ็กเกจ `Free` / `Plus` / `Team` (รายเดือนและรายปี), ทดลองใช้ Team 14 วัน, ระบบ Additional Member/Seat Limit และการจำลองการชำระเงิน (Sandbox)
3. **AI Intelligence (Research Highlight)**:
   - **AI 1: Task Time Estimation** — ทำนาย Lead Time และเปรียบเทียบกับเวลาประเมินและเวลาจริง
   - **AI 2: Delay Risk Prediction** — จำแนกความเสี่ยงความล่าช้าโดยคุม Data Leakage อย่างเคร่งครัด
   - **AI 3: Workflow Recommendation** — วิเคราะห์คอขวดและเสนอแนวทางปรับปรุงโดยอ้างอิงข้อมูลจริงในระบบ

---

## 2. คู่มือเริ่มต้นสำหรับทีมพัฒนา 2 คน (Start Here)

| บทบาท | ขอบเขตความรับผิดชอบ | คู่มือแยกเฉพาะบุคคล |
| :--- | :--- | :--- |
| **Developer 1 — Platform & SaaS** | Auth, User Profile, Workspace, Members, Invitations, 6-Role RBAC, Subscription/Billing UI & API | [DEV-1-PLATFORM-SAAS.md](docs/team/DEV-1-PLATFORM-SAAS.md) |
| **Developer 2 — Project & AI** | Project, Task/Sub-task, Workflow, Kanban, Review/Approval, Time Tracking, Notification Service, Analytics, ML Pipeline & API | [DEV-2-PROJECT-AI.md](docs/team/DEV-2-PROJECT-AI.md) |
| **งานร่วมและสัญญาเชื่อมต่อ** | Core Router, Database Base, Alembic Migrations, Notification Event Contract, RBAC/Entitlement Guards, PR Checkpoints | [SHARED-CONTRACT-AND-HANDOFF.md](docs/team/SHARED-CONTRACT-AND-HANDOFF.md) |

---

## 3. บทบาทผู้ใช้งาน (6-Role RBAC Model)

| Role | Scope | หน้าที่หลัก |
| :--- | :--- | :--- |
| **Platform Admin** | ทั้งระบบ | ดูแลบัญชีผู้ใช้ Workspace แพ็กเกจ และข้อมูลระดับแพลตฟอร์ม |
| **Workspace Owner** | Workspace | เป็นเจ้าของ Workspace จัดการ Subscription และกำหนดผู้ดูแล |
| **Workspace Admin** | Workspace | จัดการสมาชิก การตั้งค่า และสิทธิ์ภายใน Workspace ตามที่ Owner อนุญาต |
| **Project Manager** | Project | จัดการโปรเจกต์ Workflow มอบหมายงาน และตรวจสอบงาน (ไม่ให้สิทธิ์ Workspace Admin อัตโนมัติ) |
| **Member** | Workspace / Project | ปฏิบัติงานตาม Task บันทึกเวลา แสดงความคิดเห็น และส่งงานตรวจสอบ |
| **Viewer** | Workspace / Project | ดูข้อมูลที่ได้รับอนุญาตแบบอ่านอย่างเดียว |

---

## 4. สถาปัตยกรรมและเทคโนโลยี (Technology Stack)

ใช้สถาปัตยกรรมแบบ **Modular Monolith** เพื่อให้ทีม 2 คนพัฒนา ทดสอบ และ Deploy ได้คล่องตัว:

```text
+-----------------------------------+
|         Web Frontend              |
|  React + Vite + TypeScript        |
|  Tailwind + shadcn/ui + dnd-kit   |
+-----------------+-----------------+
                  | REST API (/api/v1)
                  v
+-----------------------------------+
|         FastAPI Backend           |
|  Auth / Workspace / Subscription  |
|  Project / Task / Workflow / AI   |
+--------+-----------------+--------+
         |                 |
         v                 v
+-----------------+  +--------------------+
|   PostgreSQL    |  |  ML Model Module   |
|  SQLAlchemy +   |  |  pandas + joblib + |
|    Alembic      |  |   scikit-learn     |
+-----------------+  +--------------------+
```

- **Web Frontend**: React, Vite, TypeScript, Tailwind CSS, shadcn/ui, React Router, TanStack Query, TanStack Table, dnd-kit, Recharts
- **Backend API**: Python, FastAPI, Pydantic, SQLAlchemy, Alembic, JWT / Session Auth
- **Database & AI**: PostgreSQL, pandas, NumPy, scikit-learn, matplotlib, joblib
- **Future Mobile**: React Native + Expo + TypeScript (ใช้ FastAPI REST API ชุดเดิม)

---

## 5. แผนการแบ่งเฟสการพัฒนา (Phase 0 – Phase 5)

*หมายเหตุ: กำหนดส่งเดือนตุลาคม 2027 เป็นสมมติฐานตามแผนงานปัจจุบัน ต้องยืนยันกับปฏิทินการศึกษาจริงของสถาบัน*

| Phase | ช่วงเวลา | Milestone | เป้าหมายหลัก |
| :--- | :--- | :--- | :--- |
| **Phase 0** | ธ.ค. 2026 – ม.ค. 2027 | **M1** | วิจัย ออกแบบ UI, ERD, API Contract และขึ้นโครง React+Vite / FastAPI / PostgreSQL |
| **Phase 1** | ก.พ. – มี.ค. 2027 | **M2, M3** | ระบบ Auth, Workspace, Members, 6-Role RBAC และ Project CRUD พื้นฐาน |
| **Phase 2** | เม.ย. – พ.ค. 2027 | **M4** | Invitation, Task/Sub-task, Workflow, Kanban DnD, Review/Approval, Time Tracking, Notification |
| **Phase 3** | มิ.ย. 2027 | **M5, M6** | Subscription/Trial/Limit Simulation, Descriptive Analytics, เริ่มเก็บ Dataset AI (300–500 records) และ Baseline Model |
| **Phase 4** | ก.ค. – ส.ค. 2027 | **M7** | พัฒนาและประเมินผลโมเดล ML (Time Estimation, Delay Risk, Recommendation) พร้อมเชื่อมหน้าเว็บ |
| **Phase 5** | ก.ย. – ต.ค. 2027 | **M8** | User Testing, System/Permission/Billing Testing, AI Evaluation Report, Deployment และ Final Demo |

---

## 6. ดัชนีเอกสารทั้งหมดในคลัง (Documentation Index)

### 6.1 เอกสาร Blueprint, วิศวกรรมกลาง และทีมพัฒนา
- [PROJECT-BLUEPRINT.md](docs/PROJECT-BLUEPRINT.md) — พิมพ์เขียวฉบับเต็มของโครงการ (Single Source of Truth)
- [requirements.md](docs/requirements.md) — ข้อกำหนดระบบ MoSCoW, Proposal Alignment และ Open Decisions
- [system-architecture.md](docs/system-architecture.md) — สถาปัตยกรรม Modular Monolith และ Workspace Isolation
- [database-erd.md](docs/database-erd.md) — โครงสร้างความสัมพันธ์ฐานข้อมูล PostgreSQL (4 กลุ่ม Entity)
- [api-contract.md](docs/api-contract.md) — สัญญา REST API v1 และ Event Contracts ระหว่าง Dev 1 และ Dev 2
- [ai-research-methodology.md](docs/ai-research-methodology.md) — ระเบียบวิธีวิจัย ML (RQ1–RQ3, Metrics, Anti-Leakage)
- [data-dictionary.md](docs/data-dictionary.md) — พจนานุกรมข้อมูล PostgreSQL และ AI Dataset Features
- [testing-plan.md](docs/testing-plan.md) — แผนทดสอบ 3 ระดับ (System, AI Evaluation, Usability)
- [roadmap.md](docs/roadmap.md) — แผนงาน Phase 0–5, Milestones M1–M8 และลำดับเริ่มทำใน VS Code
- [docs/team/](docs/team/SHARED-CONTRACT-AND-HANDOFF.md) — คู่มือแยกงาน `DEV-1-PLATFORM-SAAS.md`, `DEV-2-PROJECT-AI.md`, `SHARED-CONTRACT-AND-HANDOFF.md`

### 6.2 เอกสารวิชาการ 12 ฉบับ (`docs/academic/`)
| ลำดับ | เอกสาร | ลิงก์ |
| :---: | :--- | :---: |
| 01 | Use Case Diagram (6 Roles & Scope) | [01-Use-Case-Diagram.md](docs/academic/01-Use-Case-Diagram.md) |
| 02 | Use Case Descriptions | [02-Use-Case-Descriptions.md](docs/academic/02-Use-Case-Descriptions.md) |
| 03 | Activity Diagram | [03-Activity-Diagram.md](docs/academic/03-Activity-Diagram.md) |
| 04 | Domain Class Diagram | [04-Domain-Class-Diagram.md](docs/academic/04-Domain-Class-Diagram.md) |
| 05 | Sequence Diagrams | [05-Sequence-Diagrams.md](docs/academic/05-Sequence-Diagrams.md) |
| 06 | Entity-Relationship Diagram (ERD) | [06-Entity-Relationship-Diagram.md](docs/academic/06-Entity-Relationship-Diagram.md) |
| 07 | Data Dictionary | [07-Data-Dictionary.md](docs/academic/07-Data-Dictionary.md) |
| 08 | Figma Design Tokens & Wireframes | [08-Figma-Design-Tokens-And-Wireframes.md](docs/academic/08-Figma-Design-Tokens-And-Wireframes.md) |
| 09 | Deployment Diagram | [09-Deployment-Diagram.md](docs/academic/09-Deployment-Diagram.md) |
| 10 | Workflow Diagram (State Machine) | [10-Workflow-Diagram.md](docs/academic/10-Workflow-Diagram.md) |
| 11 | Test Plan & Manual Test Cases | [11-Test-Plan-And-Manual-Test-Cases.md](docs/academic/11-Test-Plan-And-Manual-Test-Cases.md) |
| 12 | Automated Testing & Evaluation | [12-Automated-Testing-Robot-Framework.md](docs/academic/12-Automated-Testing-Robot-Framework.md) |

### 6.3 เอกสารต่อยอดและการทดสอบ
- `docs/year-4-capstone/`: [01-Scope-And-Phasing-Matrix.md](docs/year-4-capstone/01-Scope-And-Phasing-Matrix.md) ถึง [06-PostgreSQL-Prisma-Migration-Schema.md](docs/year-4-capstone/06-PostgreSQL-Prisma-Migration-Schema.md)
- `docs/testing/`: [TEST_INFRA.md](docs/testing/TEST_INFRA.md) และ [TEST_READY.md](docs/testing/TEST_READY.md)
- บันทึกการพัฒนา: [PROJECT-DEVELOPMENT-LOG.md](docs/PROJECT-DEVELOPMENT-LOG.md) และ [PROJECT-DEVELOPMENT-LOG.html](docs/PROJECT-DEVELOPMENT-LOG.html)

---

## 7. โครงสร้างโฟลเดอร์เป้าหมาย (Target Structure)

```text
project-management-system/
├── AGENTS.md, AI-MEMORY.md, AI-PORTABLE-PROMPT.md, PROJECT.md, README.md
├── .agents/                          # Workspace rules (ponytail, auto-skills) & skills
├── PMS-master/                       # Consolidated Application Workspace (GitHub repo: project-management-system)
│   ├── .env.example, docker-compose.yml (Optional), README.md
│   ├── frontend/                     # React + Vite + TypeScript Web App (Shared + Dev 1 base)
│   ├── backend/                      # FastAPI + SQLAlchemy + Alembic (Shared + Dev 1 base)
│   ├── database/                     # PostgreSQL native init SQL & seed/
│   └── mobile/                       # (Future Phase) React Native + Expo (README.md placeholder)
├── docs/
│   ├── PROJECT-BLUEPRINT.md          # Canonical Blueprint
│   ├── requirements.md ... roadmap.md
│   ├── team/                         # Dev 1, Dev 2, Shared Contract guides
│   ├── academic/                     # 12 Academic Deliverables
│   ├── year-4-capstone/              # 6 Deep-dive Technical Specifications
│   ├── testing/                      # Test Infrastructure & Readiness
│   ├── master/                       # Phase 1-4 Plans & Workspace Architecture
│   ├── legacy/                       # [LEGACY ARCHIVE] Draftly v1 guides, learning, media
│   ├── PROJECT-DEVELOPMENT-LOG.md
│   └── PROJECT-DEVELOPMENT-LOG.html
├── legacy/                           # [LEGACY ARCHIVE] Draftly v1 (master/, tests/, requirements.txt) — มี snapshot ใน branch archive/draftly-v1
└── tools/                            # AI skill installers & automation utilities
```

---

## 8. ส่วนอ้างอิงระบบเดิม (Legacy Reference — Draftly v1)

โค้ดเดิมของ Draftly Content Production Management System (Express.js, MongoDB `content_management`, Next.js Admin Web, React Native Mobile App) ถูกจัดเก็บไว้ที่ [legacy/master/](legacy/master/) และบันทึก snapshot ไว้บน Git branch `archive/draftly-v1` (commit `e4c3854`) ในฐานะ **Legacy / Reference** เท่านั้น ไม่นำโค้ดระบบใหม่เข้าไปปะปนใน `legacy/master/`
- สำหรับผู้ที่ต้องการเปิดดูหรือรันระบบ Draftly v1 เดิม ดูคำสั่งได้ใน [AI-MEMORY.md](AI-MEMORY.md) หัวข้อ 9 หรือ [legacy/master/database/README-DATABASE.md](legacy/master/database/README-DATABASE.md)
