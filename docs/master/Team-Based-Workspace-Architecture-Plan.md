# Architecture Plan: Solo & Team Workspace, 6-Role RBAC & Multi-Tenant Isolation

> ปรับปรุงให้สอดคล้องกับ **AI-Powered Project Management System** ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.1, 2.3, 2.6, 8 และ 9 (แทนที่แผน Draftly Content Production เดิม)

---

## 1. Unified Solo & Team Workspace Principle

- **Solo Workspace** และ **Team Workspace** เป็นประเภทของ Workspace (`workspaces.type` = `SOLO` | `TEAM`) ไม่ใช่ Role ของผู้ใช้
- ทั้งสองรูปแบบใช้โครงสร้าง Project, Task, Workflow, Review และ Time Tracking ชุดเดียวกันทั้งหมดใน PostgreSQL เพื่อไม่ให้เกิดการแยกโค้ดหรือ Schema ซ้ำซ้อน
- ผู้ใช้คนเดียวกันสามารถเป็น `Workspace Owner` ใน Workspace หนึ่ง และเป็น `Member` หรือ `Viewer` ในอีก Workspace หนึ่งได้

---

## 2. Six-Role RBAC & Scope Boundaries

| Role | Scope | Permission Rules |
| :--- | :--- | :--- |
| **Platform Admin** | Platform | ดูแลบัญชีผู้ใช้ Workspace แพ็กเกจ และข้อมูลระบบ (แยกขาดจาก Workspace Admin) |
| **Workspace Owner** | Workspace | เป็นเจ้าของ Workspace, จัดการ Subscription/Trial/Add-on Seats และแต่งตั้ง Workspace Admin |
| **Workspace Admin** | Workspace | จัดการสมาชิก คำเชิญ การตั้งค่า และสิทธิ์ภายใน Workspace ตามที่ Owner อนุญาต |
| **Project Manager** | Project | จัดการโปรเจกต์ Workflow มอบหมายงาน และตรวจสอบงาน (**ไม่ให้สิทธิ์ Workspace Admin โดยอัตโนมัติ**) |
| **Member** | Workspace / Project | ปฏิบัติงานตาม Task ที่ได้รับมอบหมาย อัปเดตความคืบหน้า บันทึกเวลา และส่งงานตรวจ |
| **Viewer** | Workspace / Project | ดูข้อมูลที่ได้รับอนุญาตแบบอ่านอย่างเดียว (ห้ามแก้ไขข้อมูล) |

---

## 3. Backend-First Enforcement & Workspace Isolation

1. **Workspace Boundary**: ทุก Request ที่เข้าถึง Project, Task, Review, Notification, TimeLog หรือ AI Prediction ต้องตรวจสอบก่อนว่าผู้เรียกเป็นสมาชิกที่ Active ใน `workspace_id` นั้น
2. **Role Check at Backend**: ห้ามอาศัยการซ่อนปุ่มใน React UI เพียงอย่างเดียว FastAPI Dependency (`core/permissions.py`) ต้องปฏิเสธการกระทำที่ไม่มีสิทธิ์ด้วย `403 Forbidden`
3. **Seat & Project Limit Gate**:
   - นับจำนวน Active Projects เทียบกับ `plan_entitlements.max_active_projects` ก่อนสร้างโปรเจกต์
   - ตรวจสอบ Seat Limit (`included_members + addon_seats`) ก่อนสร้างคำเชิญหรือเปิดใช้งานสมาชิกผ่าน `/api/v1/invitations/accept`
   - เมื่อ Trial 14 วันหมดอายุ ระบบปรับเป็น `Free` โดยไม่ลบข้อมูลเดิมและเข้าสู่ Grace Period / Read-only policy ตามที่กำหนด
