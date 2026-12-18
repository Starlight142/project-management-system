# 7. Data Dictionary — AI-Powered Project Management System

> พจนานุกรมข้อมูลสำหรับฐานข้อมูล **PostgreSQL** และชุดข้อมูล **Machine Learning** ซิงค์ตรงกับ [data-dictionary.md](../data-dictionary.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 8 และ 10

---

## 1. Core Application Tables (PostgreSQL)

### 1.1 `users` (Dev 1)
| Attribute | Data Type | Key / Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK | รหัสประจำตัวผู้ใช้ |
| `email` | `VARCHAR(255)` | UNIQUE, NOT NULL | อีเมลเข้าสู่ระบบ |
| `password_hash` | `VARCHAR(255)` | NOT NULL | รหัสผ่านที่เข้ารหัส |
| `full_name` | `VARCHAR(150)` | NOT NULL | ชื่อ-นามสกุล |
| `is_platform_admin` | `BOOLEAN` | NOT NULL DEFAULT FALSE | สิทธิ์ผู้ดูแลระดับแพลตฟอร์ม |

### 1.2 `workspaces`, `workspace_members` & `invitations` (Dev 1)
| Table.Column | Data Type | Key / Constraints | Description |
| :--- | :--- | :--- | :--- |
| `workspaces.id` | `UUID` | PK | รหัส Workspace |
| `workspaces.type` | `VARCHAR(20)` | CHECK (`SOLO`, `TEAM`) | ประเภทพื้นที่ทำงาน (ใช้ Model ชุดเดียวกัน) |
| `workspace_members.role_id` | `UUID` | FK -> `roles.id` | บทบาทใน Workspace |
| `invitations.invite_code` | `VARCHAR(64)` | UNIQUE, NOT NULL | Invite Link/Code |
| `invitations.status` | `VARCHAR(20)` | NOT NULL | `PENDING`, `ACCEPTED`, `EXPIRED`, `REVOKED` |

### 1.3 `plans`, `subscriptions`, `trials` & `usage_records` (Dev 1)
| Table.Column | Data Type | Description |
| :--- | :--- | :--- |
| `plans.code` | `VARCHAR(30)` | `FREE`, `PLUS`, `TEAM`, `BUSINESS` |
| `plan_prices.billing_cycle` | `VARCHAR(20)` | `MONTHLY`, `ANNUAL` |
| `plan_entitlements.max_active_projects` | `INTEGER` | Free=1, Plus=3, Team=10 |
| `plan_entitlements.included_members` | `INTEGER` | Free=2, Plus=5, Team=10 |
| `subscriptions.status` | `VARCHAR(20)` | `TRIALING`, `ACTIVE`, `GRACE_PERIOD`, `EXPIRED`, `CANCELED` |
| `trials.ends_at` | `TIMESTAMPTZ` | วันหมดอายุทดลองใช้ Team 14 วัน |

### 1.4 `projects`, `workflows`, `tasks`, `task_reviews` & `time_logs` (Dev 2)
| Table.Column | Data Type | Description |
| :--- | :--- | :--- |
| `projects.project_key` | `VARCHAR(16)` | คำย่อสร้าง Task Key เช่น `PROJ` |
| `tasks.task_key` | `VARCHAR(32)` | รหัสอ้างอิงงาน เช่น `PROJ-001` |
| `tasks.parent_task_id` | `UUID` | FK -> `tasks.id` (รองรับ Sub-task) |
| `tasks.estimated_duration_hours` | `NUMERIC(8,2)` | เวลาที่ผู้ใช้ประเมิน |
| `tasks.started_at` | `TIMESTAMPTZ` | เวลาเริ่มงาน (ใช้คำนวณ Lead Time) |
| `tasks.completed_at` | `TIMESTAMPTZ` | เวลาปิดงาน (ใช้คำนวณ Lead Time) |
| `task_reviews.decision` | `VARCHAR(30)` | `PENDING`, `APPROVED`, `CHANGES_REQUESTED` |
| `time_logs.effort_minutes` | `INTEGER` | เวลาทำงานจริง (`Effort Time`) |

---

## 2. AI Dataset & Research Variables (Dev 2)

| Variable | Type | Role in ML | Anti-Leakage Note |
| :--- | :--- | :--- | :--- |
| `task_type` | Categorical | Input Feature | Known at `T_predict` |
| `priority` | Ordinal | Input Feature | Known at `T_predict` |
| `complexity` | Ordinal | Input Feature | Known at `T_predict` |
| `estimated_duration_hours` | Float | Input Feature | Known at `T_predict` |
| `subtask_count` | Integer | Input Feature | Snapshot at `T_predict` |
| `dependency_count` | Integer | Input Feature | Snapshot at `T_predict` |
| `assignee_workload` | Integer | Input Feature | Active tasks at `T_predict` only |
| `workflow_stage` | Categorical | Input Feature | Stage at `T_predict` |
| `actual_lead_time_days` | Float | Regression Target | Post-completion only (never a feature) |
| `effort_time_hours` | Float | Descriptive Metric | Kept separate from Lead Time |
| `delay_status` | Binary | Classification Target | Post-completion/overdue label only |
| `is_synthetic` | Boolean | Dataset Flag | Separates real vs synthetic records |
