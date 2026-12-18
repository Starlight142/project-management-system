# 1. Project Scoping & Phasing Matrix (การแบ่งขอบเขตและเฟสงาน)

> ปรับปรุงให้สอดคล้องกับ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) สำหรับ **AI-Powered Project Management System** (พัฒนาโดย Developer 2 คน; หมายเหตุ: ไฟล์นี้เคยใช้ในบริบท Draftly Content Production System ก่อนการเปลี่ยนทิศทางสู่ General-Purpose Project Management)

---

## 1. หลักการควบคุมขอบเขตสำหรับทีม 2 คน

1. **Core Before Intelligence**: ระบบแกนกลาง (Auth, Workspace, Project, Task, Workflow, Kanban, Review, Time Tracking) ต้องเสถียรและเริ่มเก็บข้อมูลจริงได้ก่อน จึงฝึกและประเมินโมเดล AI
2. **Modular Monolith**: ใช้ FastAPI + PostgreSQL + scikit-learn ใน Backend เดียวกันเพื่อลดภาระการ Deploy และ Debug
3. **Strict Out-of-Scope Enforcement**: ตัดงานนอกขอบเขตออกชัดเจน (Desktop App, Template Marketplace, Enterprise Integrations, Production Payment Gateway, General AI Chatbot, Self-hosted LLM Fine-tuning, Advanced Automation Builder, Automatic Task Assignment, Cross-workspace training without consent)

---

## 2. ตารางขอบเขตงานตาม 3 กลุ่มหลักและเฟสการพัฒนา

| โดเมนงาน | Must Have (Phase 1–3) | Research Highlight / Should Have (Phase 3–5) | Future / Out of Scope |
| :--- | :--- | :--- | :--- |
| **1. Platform, Workspace & RBAC (Dev 1)** | • Authentication & Profile<br>• Solo & Team Workspace (ใช้โมเดลชุดเดียวกัน)<br>• Invite Link / Invite Code (`Pending`/`Accepted`/`Expired`/`Revoked`)<br>• 6-Role RBAC & Backend Workspace Isolation | • Email Invitation (ทางเลือกถ้าพร้อม)<br>• Usability & Security/Isolation Testing | • Enterprise SSO / SAML<br>• Desktop Software Client |
| **2. Project, Task & Workflow (Dev 2)** | • Project CRUD (`Overview`, `Board`, `List`)<br>• Task / Sub-task (`PROJ-001`) & Dependency<br>• Configurable Workflow & Kanban DnD<br>• List Search / Filter / Sort | • Project / Workflow Templates (`Should Have`)<br>• Milestones, Timeline & Calendar (`Should Have`) | • Marketplace สำหรับซื้อขาย Template<br>• Advanced Automation Builder |
| **3. Review, Notification & Tracking (Dev 2)** | • Review & Approval (`Changes Requested` / `Approved` แยกจาก `Done`)<br>• Comments, Mentions & Activity Log<br>• In-App Notifications (Event Contract)<br>• Time Tracking (`Estimated`, `Lead Time`, `Effort Time`) | • File Attachment Upload (MVP ใช้ External Links ก่อน)<br>• Notification Preferences (Optional) | • Email / Push Notification เต็มรูปแบบ (Future) |
| **4. SaaS & Subscription (Dev 1)** | • Plans: `Free`, `Plus`, `Team` (Monthly/Annual)<br>• 14-day Team Trial (ไม่เก็บเงิน/ลบข้อมูลอัตโนมัติ)<br>• Active Project & Seat Limit Guards (Backend)<br>• Additional Member Add-on & Payment Simulation | • Grace Period & Read-only / Archive policy เมื่อเกิน Free Limit<br>• Proration logic | • Production Payment Gateway รับเงินจริง |
| **5. Analytics & AI Research (Dev 2)** | • Descriptive Analytics (ฐานก่อน AI)<br>• Dataset Pipeline (เป้าวางแผน 300–500 records)<br>• Baseline Regression & Classification | • AI 1: Task Time Estimation (Lead Time)<br>• AI 2: Delay Risk Prediction (Anti-Leakage)<br>• AI 3: Workflow Recommendation (Analytical)<br>• Experiment Evaluation & User Study | • General AI Chatbot<br>• LLM Fine-tuning<br>• Automatic Task Assignment<br>• Cross-workspace training without consent |
| **6. Database & Mobile** | • PostgreSQL + SQLAlchemy + Alembic<br>• Responsive Web Design (Mobile Browser) | • Data Quality & Migration Governance | • React Native + Expo Mobile App (`mobile/` — หลัง Web เสถียร) |
