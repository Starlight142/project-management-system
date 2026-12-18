# Database Entity-Relationship Design (database-erd.md)

> โครงสร้างฐานข้อมูลเชิงแนวคิดและตรรกะบน **PostgreSQL** (จัดการผ่าน **SQLAlchemy + Alembic**) สำหรับ **AI-Powered Project Management System** ครอบคลุม Entity ทั้ง 4 กลุ่มตาม [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md)

---

## 1. Entity-Relationship Diagram (Mermaid)

```mermaid
erDiagram
    USERS ||--o{ WORKSPACE_MEMBERS : "belongs to"
    WORKSPACES ||--o{ WORKSPACE_MEMBERS : "has"
    ROLES ||--o{ WORKSPACE_MEMBERS : "assigned"
    ROLES ||--o{ ROLE_PERMISSIONS : "grants"
    PERMISSIONS ||--o{ ROLE_PERMISSIONS : "mapped"
    WORKSPACES ||--o{ INVITATIONS : "issues"
    WORKSPACES ||--o{ NOTIFICATIONS : "scopes"
    USERS ||--o{ NOTIFICATIONS : "receives"

    WORKSPACES ||--o{ PROJECTS : "owns"
    PROJECTS ||--o{ PROJECT_MEMBERS : "has"
    USERS ||--o{ PROJECT_MEMBERS : "participates"
    PROJECTS ||--o{ WORKFLOWS : "uses"
    WORKFLOWS ||--o{ WORKFLOW_STATUSES : "defines"
    PROJECTS ||--o{ TASKS : "contains"
    PROJECTS ||--o{ PROJECT_MILESTONES : "tracks"
    TASKS ||--o{ TASKS : "parent of subtask"
    TASKS ||--o{ TASK_DEPENDENCIES : "depends on"
    TASKS ||--o{ TASK_STATUS_HISTORY : "transitions"
    TASKS ||--o{ COMMENTS : "discusses"
    TASKS ||--o{ TASK_REVIEWS : "reviewed in"
    TASKS ||--o{ TASK_ATTACHMENTS : "links"
    TASKS ||--o{ TIME_LOGS : "records"
    WORKSPACES ||--o{ ACTIVITY_LOGS : "audits"

    PLANS ||--o{ PLAN_PRICES : "priced by"
    PLANS ||--o{ PLAN_ENTITLEMENTS : "limits"
    WORKSPACES ||--o{ SUBSCRIPTIONS : "subscribes"
    PLANS ||--o{ SUBSCRIPTIONS : "active plan"
    SUBSCRIPTIONS ||--o{ SUBSCRIPTION_ITEMS : "add-on seats"
    SUBSCRIPTIONS ||--o{ TRIALS : "trial window"
    SUBSCRIPTIONS ||--o{ INVOICES : "bills"
    INVOICES ||--o{ PAYMENTS : "paid via"
    WORKSPACES ||--o{ USAGE_RECORDS : "tracks usage"

    AI_MODEL_VERSIONS ||--o{ MODEL_EVALUATIONS : "evaluated by"
    AI_MODEL_VERSIONS ||--o{ AI_PREDICTIONS : "produces"
    TASKS ||--o{ AI_PREDICTIONS : "predicted for"
    TASKS ||--o{ DATASET_RECORDS : "snapshot source"
```

---

## 2. สรุป Entity ทั้ง 4 กลุ่ม (อ้างอิง Blueprint Section 8)

### 2.1 User, Workspace & Permission (Owner: Dev 1, ยกเว้น Notification: Dev 2)
- `users`: บัญชีผู้ใช้แพลตฟอร์ม, สถานะ `is_platform_admin`, password hash
- `workspaces`: พื้นที่ทำงาน (`type`: `SOLO` | `TEAM`), `owner_id`, สถานะ `archived_at`
- `workspace_members`: ความสัมพันธ์ User-Workspace พร้อม `role_id` และสถานะสมาชิก
- `roles`, `permissions`, `role_permissions`: นิยามสิทธิ์ระดับ Platform, Workspace และ Project
- `invitations`: คำเชิญเข้า Workspace (`invite_code` / token, `status`: `PENDING` | `ACCEPTED` | `EXPIRED` | `REVOKED`, `expires_at`, `max_uses`)
- `notifications`, `notification_preferences` (Optional): การแจ้งเตือน In-App แยกตาม `workspace_id` และ `user_id`

### 2.2 Project, Task & Workflow (Owner: Dev 2)
- `projects`: โปรเจกต์ใน Workspace พร้อม `project_key` (เช่น `PROJ` เพื่อสร้าง Task Key `PROJ-001`), `visibility`, `archived_at`
- `project_members`: กำหนดบทบาทระดับ Project (เช่น `Project Manager`, `Member`, `Viewer`)
- `workflows`, `workflow_statuses`: สถานะงานที่ปรับแต่งได้และลำดับ Workflow
- `tasks`: งานหลักและ Sub-task (`parent_task_id`), `task_key`, `task_type`, `priority`, `complexity`, `status_id`, `assignee_id`, `estimated_duration`, `due_date`, `started_at`, `completed_at`
- `task_dependencies`: ความสัมพันธ์ของงานที่ต้องรอกัน
- `task_status_history`: บันทึกทุกครั้งที่ Task เปลี่ยนสถานะพร้อม Timestamp เพื่อใช้คำนวณ Lead Time และวิเคราะห์คอขวด
- `comments`: ความคิดเห็นและ Mention ภายใน Task
- `task_reviews` (ReviewRequest): ประวัติการส่งตรวจ, `reviewer_id`, `decision` (`PENDING` | `APPROVED` | `CHANGES_REQUESTED`), `comment`, `reviewed_at`
- `task_attachments`: ลิงก์ส่งมอบงานหรือข้อมูลไฟล์แนบประกอบ Task
- `activity_logs`: ประวัติการดำเนินงานระดับ Workspace/Project/Task
- `time_logs`: บันทึกชั่วโมงการทำงานจริง (`effort_minutes` / `duration_hours`) เพื่อแยกจาก Lead Time
- `project_milestones` (Should Have), `project_templates` / `workflow_templates` (Optional)

### 2.3 Subscription & Billing (Owner: Dev 1)
- `plans`: `Free`, `Plus`, `Team`, `Business` (TBD)
- `plan_prices`: ราคาตาม `billing_cycle` (`MONTHLY` | `ANNUAL`)
- `plan_entitlements`: โควตาต่อแพ็กเกจ (เช่น `max_active_projects`, `included_members`, `allow_addon_seats`)
- `subscriptions`, `subscription_items`: สถานะ Subscription ของ Workspace และรายการ Add-on Seats
- `trials`: ประวัติ 14-day Trial ของ Workspace
- `invoices`, `payments`: ประวัติใบแจ้งหนี้และข้อมูลจำลองการชำระเงิน (Sandbox/Simulation)
- `usage_records`: ค่าการใช้งานจริง (Active Projects, Active Seats, Storage) สำหรับ Entitlement Gate

### 2.4 AI & Research (Owner: Dev 2)
- `dataset_records`: Snapshot Feature ณ เวลาทำนาย (`T_predict`) พร้อมระบุ Flag `is_synthetic` แยกข้อมูลจริงและข้อมูลสังเคราะห์
- `ai_model_versions`: เวอร์ชันโมเดลที่ฝึก พารามิเตอร์ และ Path ของ Artifact (`joblib`)
- `model_evaluations`: ผลการทดลองเทียบกับ Baseline (`MAE`, `RMSE`, `R2`, `Precision`, `Recall`, `F1`, `ROC_AUC`, `PR_AUC`)
- `ai_predictions`: ประวัติการทำนาย (`predicted_lead_time`, `delay_risk_level`, `risk_factors`, `model_version_id`, `predicted_at`) เพื่อเทียบกับค่าจริงเมื่อจบงาน

---

## 3. หลักการออกแบบฐานข้อมูลที่ต้องปฏิบัติตาม

1. **Workspace Isolation**: ข้อมูลทุกตารางภายใต้ Workspace ต้องผูกกับ `workspace_id` และตรวจสอบสิทธิ์ทุกครั้งก่อน Query
2. **Foreign Keys & Referential Integrity**: บังคับ FK และกำหนด `ON DELETE` ที่ปลอดภัยต่อข้อมูลประวัติ
3. **Alembic Migrations**: ห้ามแก้ Schema บนฐานข้อมูลด้วยมือโดยไม่สร้าง Alembic migration script
4. **Standard UTC Timestamps**: เก็บเวลาทั้งหมดเป็น `TIMESTAMPTZ` (UTC) และแปลง Time Zone ที่ Frontend
5. **Time Metric Separation**: แยก `estimated_duration`, `actual_lead_time` (จาก `started_at` ถึง `completed_at`) และ `effort_time` (ผลรวมจาก `time_logs`) ออกจากกันอย่างเด็ดขาด
6. **Status History Preservation**: บันทึก `task_status_history` ทุกครั้งเพื่อใช้วิเคราะห์คอขวดและหลีกเลี่ยง Data Leakage
7. **Soft Delete / Archive**: ใช้ `archived_at` หรือ `deleted_at` สำหรับ Project/Task/Workspace โดยเฉพาะเมื่อ Trial หมดอายุ ห้ามลบข้อมูลผู้ใช้โดยอัตโนมัติ
