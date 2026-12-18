# 8. Figma Design Tokens & UI Architecture Guide

> แนวทางการออกแบบหน้าจอ Web Application แบบ **Jira-inspired General-Purpose Project Management System** และกลยุทธ์ Responsive Web + Future Mobile (อ้างอิง [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 3 และ 4.1)  
> *หมายเหตุ: ภาพ Wireframe เก่าในคลังเป็นเวอร์ชัน Draftly v1 (Legacy) รออัปเดต Figma Mockup สำหรับระบบใหม่ใน Phase 0*

---

## 1. Desktop Web Layout Architecture (Jira-Inspired, Original Branding)

- **Top Navigation Bar**:
  - Workspace Selector (สลับ `Solo` / `Team` Workspace)
  - Global Search
  - Quick Create (`+ Create Task / Project`)
  - In-App Notifications Bell + Unread Badge
  - User Profile Menu
- **Left Sidebar**:
  - `Dashboard`, `Projects`, `My Work` (รวมรายการ Approvals ตามความเหมาะสม), `Calendar`, `Reports`, `Members`, `Settings` (และ `Billing` สำหรับ Workspace Owner/Admin)
- **Main Content Area**:
  - แสดงมุมมองที่ใช้ข้อมูลชุดเดียวกันภายใน Project: `Overview`, `Board` (Kanban Drag & Drop ด้วย `dnd-kit`), `List` (ตารางค้นหา/กรอง/เรียงลำดับด้วย `TanStack Table`), `Timeline` (Optional), `Calendar` (Optional), `Reports` (`Recharts`), `Settings`

---

## 2. Task / Issue Card & Detail Drawer Specification

### 2.1 Kanban / List Card Minimum Fields
- Task Key (เช่น `PROJ-001`)
- Title
- Workflow Status Badge
- Priority Indicator
- Assignee Avatar
- Due Date
- Task Type Label

### 2.2 Task Detail Drawer / Modal
- รายละเอียดและคำอธิบายงาน
- Sub-tasks และ Task Dependencies
- Comments & Work Updates (พร้อม Mention)
- Review / Approval History (`APPROVED` / `CHANGES_REQUESTED` และความเห็นผู้ตรวจ)
- Deliverables / External Links (และ File Attachments หากเปิดใช้งาน)
- Activity History (`activity_logs` & `task_status_history`)
- Time Logs (`Estimated Duration`, `Effort Time`) และ AI Prediction Panel (`Predicted Lead Time`, `Delay Risk Level & Factors`)

---

## 3. Design System Stack & Responsive Strategy

- **UI Framework**: React + TypeScript + Tailwind CSS + `shadcn/ui`
- **Charts & Tables**: `Recharts` (Analytics & AI Evaluation), `TanStack Table` (List & Billing History), `dnd-kit` (Kanban)
- **Mobile Browser Responsive Strategy**: ใช้ Tailwind Responsive Breakpoints (`sm`, `md`, `lg`) เพื่อให้ใช้งานผ่าน Mobile Browser ได้ตั้งแต่วันแรก (ไม่ต้องทำ Desktop App)
- **Future Mobile App (`mobile/`)**: React Native + Expo หลัง Web เสถียร โดยเน้นดู Project, อัปเดต Task, เปลี่ยนสถานะ, คอมเมนต์, บันทึกเวลา และรับ Notification (ไม่ยกหน้า Admin/Billing ทั้งหมดไปใส่)
