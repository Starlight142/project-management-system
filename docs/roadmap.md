# Development Roadmap & Bootstrap Guide (roadmap.md)

> แผนการพัฒนาแบ่งเป็น **Phase 0 – Phase 5** สำหรับทีม Developer 2 คน (อ้างอิง [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md) Section 11, 12, 17)  
> *หมายเหตุ: กำหนดส่งเดือนตุลาคม 2027 เป็นสมมติฐานตามแผนงานปัจจุบัน ต้องยืนยันกับวันส่งจริงของสถาบัน*

---

## 1. Master Phased Roadmap (Phase 0 – Phase 5)

| Phase | ช่วงเวลา (สมมติฐาน 2027) | Milestones | Developer 1 (Platform & SaaS) | Developer 2 (Project Management & AI) | Integration Checkpoint |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Phase 0: Research, Design & Bootstrap** | ธ.ค. 2026 – ม.ค. 2027 | **M1** | Auth/Workspace UI Design, Requirements, ร่วมออกแบบ ERD & API Contract | Project/Task/Kanban UI Design, ขึ้นโครง FastAPI + PostgreSQL + Swagger, ร่วมออกแบบ ERD & API Contract | Frontend (Vite) & Backend (FastAPI + PG) รันได้ พร้อมเอกสารกลางครบ |
| **Phase 1: Foundation & Base Modules** | ก.พ. – มี.ค. 2027 | **M2, M3** | Auth (Register/Login/Profile), Workspace (Solo/Team), Members, 6-Role RBAC | Project CRUD, API Integration, Project Shell Views | สมัครสมาชิก สร้าง Workspace และสร้าง Project ได้พร้อมตรวจสิทธิ์ Backend |
| **Phase 2: Core PM & Collaboration** | เม.ย. – พ.ค. 2027 | **M4** | เชื่อม Workspace/Permission ข้ามโมดูล, Invitation (Link/Code + Statuses), ส่ง Notification Event ตาม Contract | Task/Sub-task, Dependency, Workflow, Kanban DnD, Review & Approval, Time Tracking, Activity Log, Notification Service | Kanban, Workflow, Review/Approval, Notification และ Time Tracking ทำงานครบ |
| **Phase 3: SaaS, Analytics & AI Dataset** | มิ.ย. 2027 | **M5, M6** | Subscription Plans (Free/Plus/Team), 14-day Trial, Seat/Project Limit, Payment Simulation, In-App Notification UI | Descriptive Analytics API, Notification Events, AI Dataset Pipeline (เป้า 300–500 records) และ Baseline Model | Subscription/Limit ทำงานได้ + Dataset พร้อมและมี Baseline Model |
| **Phase 4: AI Intelligence & Integration** | ก.ค. – ส.ค. 2027 | **M7** | AI Dashboard/Visualization UI และช่วยตรวจสอบ Data Quality | Train/Evaluate Models (Time Estimation, Delay Risk), Workflow Recommendation, Prediction API, Anti-Leakage Check | AI Models ผ่านการประเมินและเรียกใช้จาก Web UI ได้ |
| **Phase 5: Testing, Evaluation & Delivery** | ก.ย. – ต.ค. 2027 | **M8** | UX/Usability Testing, Permission & Billing Test Cases, UI Fix, Demo & Presentation | AI Evaluation Report, Backend/Integration Testing, Deployment, Model Report, Demo & Presentation | User Testing, รายงาน และ Final Demo สมบูรณ์ |
| **Future Phase** | หลัง Web เสถียร | — | ใช้ Auth / Workspace / Subscription API เดิม | พัฒนา React Native + Expo (`mobile/`) เชื่อม REST API เดิม | Mobile ใช้งานหลักได้บน API ชุดเดิม |

---

## 2. Milestones Checklist (M1 – M8)

- **Milestone 1**: Frontend และ Backend รันได้ พร้อมเอกสาร Architecture / ERD / API Contract
- **Milestone 2**: สมัครสมาชิกและสร้าง Workspace (`Solo` / `Team`) ได้
- **Milestone 3**: สร้าง Project และ Task (`PROJ-001`) ได้
- **Milestone 4**: Kanban, Workflow, Review/Approval, Notification และ Time Tracking ใช้งานได้ (เริ่มเก็บข้อมูล AI ทันที)
- **Milestone 5**: Subscription, Trial 14 วัน และ Package Limit ทำงานได้
- **Milestone 6**: Dataset พร้อมและมี Baseline Model
- **Milestone 7**: AI Model ผ่านการประเมินและเชื่อมกับ Web UI
- **Milestone 8**: User Testing, รายงาน และ Final Demo เสร็จสมบูรณ์

---

## 3. VS Code Bootstrap Order (10 ขั้นตอนแรก — ห้ามสร้างทุกอย่างพร้อมกัน)

1. เตรียม GitHub Repository กลางและ Branch Strategy (`main`, `develop`, `feature/<name>`, `fix/<name>`)
2. สร้างโฟลเดอร์ `frontend/`, `backend/`, `database/`, `docs/` และ `.env.example`
3. ขึ้นโครง React + Vite + TypeScript ใน `frontend/` ให้รันได้
4. ขึ้นโครง FastAPI ใน `backend/` ให้เปิด Swagger UI (`/docs`) ได้
5. เตรียม PostgreSQL ผ่าน `docker-compose.yml` และทดสอบ Alembic + DB Connection
6. ทบทวนและยืนยัน `docs/system-architecture.md`
7. ยืนยัน `docs/database-erd.md` และ `docs/data-dictionary.md`
8. ยืนยัน `docs/api-contract.md` ระหว่าง Dev 1 และ Dev 2
9. แบ่ง Feature Branch และเริ่มพัฒนา Authentication / Workspace / Project ทีละโมดูล
10. พัฒนา Task และ Time Tracking เพื่อเริ่มเก็บข้อมูล AI ตั้งแต่เนิ่นๆ

---

## 4. Git Branch & Pull Request Rules

- ตัวอย่างชื่อ Branch:
  - Dev 1: `feature/auth-register`, `feature/workspace-management`, `feature/invitations`, `feature/subscription-billing`
  - Dev 2: `feature/project-crud`, `feature/kanban-board`, `feature/task-review`, `feature/task-time-tracking`, `feature/ai-estimation`
  - แก้บั๊ก: `fix/<issue-name>`
- ห้าม Push โค้ดที่ยังไม่ทดสอบเข้า `main` โดยตรง
- ทุก PR ต้องระบุสิ่งที่เปลี่ยน วิธีทดสอบ และผ่าน Review จากเพื่อนร่วมทีมอย่างน้อย 1 คน
- ห้ามแก้ API Contract, Core Files หรือ Alembic Migration โดยไม่แจ้งคู่พัฒนา
