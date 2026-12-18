# Phase 1: Foundation & Base Modules (Auth, Workspace, RBAC & Project Base)

> แผนการดำเนินงาน Phase 1 (ก.พ. – มี.ค. 2027 ตามสมมติฐาน) ครอบคลุม **Milestones M2–M3** ของ **AI-Powered Project Management System**  
> อ้างอิง [roadmap.md](../roadmap.md) และคู่มือแยกทีม [DEV-1-PLATFORM-SAAS.md](../team/DEV-1-PLATFORM-SAAS.md) / [DEV-2-PROJECT-AI.md](../team/DEV-2-PROJECT-AI.md)

---

## 1. Prerequisites from Phase 0 (M1)
- โครงสร้าง `frontend/` (React + Vite + TS) และ `backend/` (FastAPI + SQLAlchemy + Alembic) รันได้
- PostgreSQL พร้อมใช้งานผ่าน Docker Compose และมี Initial Migration
- ตกลง `docs/database-erd.md` และ `docs/api-contract.md` ร่วมกันแล้ว

---

## 2. Deliverables แยกตามผู้พัฒนา

### Developer 1 — Platform & RBAC Foundation
- ระบบ Authentication (`POST /api/v1/auth/register`, `login`, logout, profile)
- Workspace Management รองรับทั้ง `SOLO` และ `TEAM` บน Schema เดียวกัน
- Member Management (`GET /api/v1/workspaces/{id}/members`)
- ระบบ 6-Role RBAC (`Platform Admin`, `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member`, `Viewer`) และ Backend Guard (`core/permissions.py`)

### Developer 2 — Project Base & API Integration
- ระบบ Project Management (`POST /api/v1/projects`, `GET /api/v1/projects`) พร้อม `project_key`, `visibility`, archive
- เชื่อมต่อ Auth & Workspace Context จาก Dev 1
- หน้า UI หลัก: Desktop Jira-inspired Shell (Top Nav + Left Sidebar + Project Overview)

---

## 3. Verification Gate (Checkpoint 1)
- สมัครสมาชิก สร้าง Workspace (`SOLO` / `TEAM`) และสร้าง Project ได้
- ทดสอบ **Workspace Isolation** และยืนยันว่า `Project Manager` ไม่ได้รับสิทธิ์ `Workspace Admin` โดยอัตโนมัติ
