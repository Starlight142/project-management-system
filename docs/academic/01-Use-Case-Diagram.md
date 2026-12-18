# 1. Use Case Diagram — AI-Powered Project Management System

> เอกสารกำหนดขอบเขตระบบ (System Boundary), บทบาทผู้ใช้ 6 ระดับ และ Use Cases หลักของ **AI-Powered Project Management System** ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md)  
> *หมายเหตุ: แผนภาพไบนารีเดิมใน `docs/academic/diagrams/use-case-diagram.*` เป็นเวอร์ชัน Draftly v1 (Legacy) รอการวาดอัปเดตในรอบถัดไป ด้านล่างนี้เป็นแผนภาพ Mermaid ฉบับปัจจุบัน*

---

## 1. แผนภาพขอบเขตระบบและ Use Cases (Mermaid)

```mermaid
flowchart LR
    PA["Platform Admin"]
    WO["Workspace Owner"]
    WA["Workspace Admin"]
    PM["Project Manager"]
    MB["Member"]
    VW["Viewer"]

    subgraph System["AI-Powered Project Management System"]
        UC01["UC-01: Authentication & Profile"]
        UC02["UC-02: Manage Solo/Team Workspace"]
        UC03["UC-03: Invite & Manage Members"]
        UC04["UC-04: Manage Subscription, Trial & Seats"]
        UC05["UC-05: Platform Administration"]
        UC06["UC-06: Manage Projects & Workflows"]
        UC07["UC-07: Manage Tasks, Subtasks & Dependencies"]
        UC08["UC-08: Kanban Drag-Drop & List View"]
        UC09["UC-09: Review, Changes Requested & Approval"]
        UC10["UC-10: Log Time & View Notifications"]
        UC11["UC-11: Descriptive Analytics & Reports"]
        UC12["UC-12: AI Time Estimation, Delay Risk & Recommendations"]
    end

    PA --> UC01
    PA --> UC05
    WO --> UC02
    WO --> UC03
    WO --> UC04
    WA --> UC02
    WA --> UC03
    WA --> UC06
    PM --> UC06
    PM --> UC07
    PM --> UC08
    PM --> UC09
    PM --> UC11
    PM --> UC12
    MB --> UC01
    MB --> UC07
    MB --> UC08
    MB --> UC09
    MB --> UC10
    MB --> UC12
    VW --> UC01
    VW --> UC08
    VW --> UC11
```

---

## 2. นิยามบทบาทผู้ใช้ (6 Roles across Platform, Workspace & Project)

| Role | Scope | หน้าที่และขอบเขตสิทธิ์ |
| :--- | :--- | :--- |
| **Platform Admin** | Platform | ดูแลบัญชีผู้ใช้ Workspace แพ็กเกจ และข้อมูลระบบ (แยกจาก Workspace Admin) |
| **Workspace Owner** | Workspace | เป็นเจ้าของ Workspace (`SOLO` / `TEAM`), จัดการ Subscription/Trial/Seats และกำหนด Admin |
| **Workspace Admin** | Workspace | จัดการสมาชิก คำเชิญ การตั้งค่า และสิทธิ์ภายใน Workspace ตามที่ Owner อนุญาต |
| **Project Manager** | Project | จัดการโปรเจกต์ Workflow มอบหมาย Task และตรวจสอบงาน (ไม่ให้สิทธิ์ Workspace Admin อัตโนมัติ) |
| **Member** | Workspace / Project | ปฏิบัติงานตาม Task, เปลี่ยนสถานะบน Board/List, บันทึกเวลา, แสดงความเห็น, ส่งงานตรวจสอบ |
| **Viewer** | Workspace / Project | ดูข้อมูลที่ได้รับอนุญาตแบบอ่านอย่างเดียว (ห้ามแก้ไขข้อมูล) |

---

## 3. สรุปกลุ่ม Use Cases หลัก (12 Use Cases)

| รหัส | Use Case | Actors หลัก | Owner |
| :--- | :--- | :--- | :---: |
| **UC-01** | Authentication & Profile Management | All Roles | Dev 1 |
| **UC-02** | Manage Solo & Team Workspaces | Workspace Owner, Workspace Admin | Dev 1 |
| **UC-03** | Invite & Manage Workspace Members (Link/Code + Statuses) | Workspace Owner, Workspace Admin, Member | Dev 1 |
| **UC-04** | Manage Subscription, 14-Day Trial, Add-on Seats & Billing Simulation | Workspace Owner | Dev 1 |
| **UC-05** | Platform Governance (Users, Workspaces, Plans) | Platform Admin | Dev 1 |
| **UC-06** | Manage Projects & Configurable Workflows | Workspace Admin, Project Manager | Dev 2 |
| **UC-07** | Manage Tasks, Sub-tasks (`PROJ-001`) & Dependencies | Project Manager, Member | Dev 2 |
| **UC-08** | Operate Kanban Board (Drag & Drop) & List View | Project Manager, Member, Viewer (Read-only) | Dev 2 |
| **UC-09** | Submit Review, Changes Requested & Approval | Project Manager, Member | Dev 2 |
| **UC-10** | Track Time (`Effort Time`), Comments, Activity Log & In-App Notifications | Project Manager, Member | Dev 2 |
| **UC-11** | View Dashboard & Descriptive Analytics | Workspace Owner/Admin, Project Manager, Member, Viewer | Dev 2 |
| **UC-12** | Request AI Time Estimation, Delay Risk & Workflow Recommendations | Workspace Owner/Admin, Project Manager, Member | Dev 2 |
