# 6. Entity-Relationship Diagram (ERD) — PostgreSQL Schema

> แผนภาพความสัมพันธ์ฐานข้อมูลบน **PostgreSQL** สำหรับ **AI-Powered Project Management System** ซิงค์ตรงกับ [database-erd.md](../database-erd.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 8  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

```mermaid
erDiagram
    USERS ||--o{ WORKSPACE_MEMBERS : "member of"
    WORKSPACES ||--o{ WORKSPACE_MEMBERS : "contains"
    ROLES ||--o{ WORKSPACE_MEMBERS : "assigns"
    ROLES ||--o{ ROLE_PERMISSIONS : "has"
    PERMISSIONS ||--o{ ROLE_PERMISSIONS : "included in"
    WORKSPACES ||--o{ INVITATIONS : "generates"
    WORKSPACES ||--o{ NOTIFICATIONS : "isolates"
    USERS ||--o{ NOTIFICATIONS : "receives"

    WORKSPACES ||--o{ PROJECTS : "owns"
    PROJECTS ||--o{ PROJECT_MEMBERS : "assigns"
    PROJECTS ||--o{ WORKFLOWS : "configures"
    WORKFLOWS ||--o{ WORKFLOW_STATUSES : "has stages"
    PROJECTS ||--o{ TASKS : "contains"
    PROJECTS ||--o{ PROJECT_MILESTONES : "schedules"
    TASKS ||--o{ TASKS : "subtask of"
    TASKS ||--o{ TASK_DEPENDENCIES : "depends on"
    TASKS ||--o{ TASK_STATUS_HISTORY : "logs stage"
    TASKS ||--o{ COMMENTS : "has"
    TASKS ||--o{ TASK_REVIEWS : "reviewed in"
    TASKS ||--o{ TASK_ATTACHMENTS : "delivers"
    TASKS ||--o{ TIME_LOGS : "tracks effort"
    WORKSPACES ||--o{ ACTIVITY_LOGS : "records"

    PLANS ||--o{ PLAN_PRICES : "prices"
    PLANS ||--o{ PLAN_ENTITLEMENTS : "limits"
    WORKSPACES ||--o{ SUBSCRIPTIONS : "holds"
    SUBSCRIPTIONS ||--o{ SUBSCRIPTION_ITEMS : "addon seats"
    SUBSCRIPTIONS ||--o{ TRIALS : "14-day trial"
    SUBSCRIPTIONS ||--o{ INVOICES : "issues"
    INVOICES ||--o{ PAYMENTS : "settles"
    WORKSPACES ||--o{ USAGE_RECORDS : "tracks"

    AI_MODEL_VERSIONS ||--o{ MODEL_EVALUATIONS : "benchmarked"
    AI_MODEL_VERSIONS ||--o{ AI_PREDICTIONS : "predicts"
    TASKS ||--o{ AI_PREDICTIONS : "evaluated for"
    TASKS ||--o{ DATASET_RECORDS : "snapshot"
```

## หลักการสำคัญของ Schema
- **Workspace Multi-Tenant Isolation**: ทุกตารางหลักอ้างอิง `workspace_id` เพื่อตรวจสอบสิทธิ์ที่ Backend
- **Time Metric Separation**: แยก `estimated_duration_hours`, `actual_lead_time` (จาก `started_at` ถึง `completed_at`) และ `effort_minutes` (`time_logs`) ออกจากกัน
- **Auditability & Soft Delete**: เก็บ `task_status_history` เพื่อวิเคราะห์คอขวดและใช้อ้างอิง Timestamp ป้องกัน Data Leakage พร้อมใช้ `archived_at` แทนการลบข้อมูลถาวรโดยอัตโนมัติ
