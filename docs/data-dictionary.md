# Data Dictionary (data-dictionary.md)

> พจนานุกรมข้อมูลสำหรับ **AI-Powered Project Management System** ครอบคลุมทั้งฐานข้อมูล PostgreSQL และ Dataset สำหรับ Machine Learning (อ้างอิง [database-erd.md](./database-erd.md) และ [ai-research-methodology.md](./ai-research-methodology.md))

---

## Part 1: PostgreSQL Application Schema Dictionary

### 1.1 `users` (Dev 1)
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK | รหัสผู้ใช้ |
| `email` | `VARCHAR(255)` | UNIQUE, NOT NULL | อีเมลเข้าสู่ระบบ |
| `password_hash` | `VARCHAR(255)` | NOT NULL | รหัสผ่านที่แฮชแล้ว |
| `full_name` | `VARCHAR(150)` | NOT NULL | ชื่อ-นามสกุลที่แสดงผล |
| `is_platform_admin` | `BOOLEAN` | DEFAULT FALSE | สิทธิ์ผู้ดูแลแพลตฟอร์ม (แยกจาก Workspace Admin) |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | เวลาสร้างบัญชี (UTC) |

### 1.2 `workspaces` & `workspace_members` (Dev 1)
| Table / Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `workspaces.id` | `UUID` | PK | รหัส Workspace |
| `workspaces.name` | `VARCHAR(150)` | NOT NULL | ชื่อ Workspace |
| `workspaces.type` | `VARCHAR(20)` | CHECK (`SOLO`, `TEAM`) | ประเภทพื้นที่ทำงาน (ใช้โมเดล Project/Task ชุดเดียวกัน) |
| `workspaces.owner_id` | `UUID` | FK -> `users.id` | เจ้าของ Workspace |
| `workspaces.archived_at` | `TIMESTAMPTZ` | NULLABLE | Soft Archive |
| `workspace_members.workspace_id` | `UUID` | FK -> `workspaces.id` | รหัส Workspace |
| `workspace_members.user_id` | `UUID` | FK -> `users.id` | รหัสผู้ใช้ |
| `workspace_members.role_id` | `UUID` | FK -> `roles.id` | บทบาท (`Workspace Owner`, `Workspace Admin`, `Member`, `Viewer`) |
| `workspace_members.status` | `VARCHAR(20)` | NOT NULL | `ACTIVE`, `SUSPENDED`, `REMOVED` |

### 1.3 `invitations` (Dev 1)
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK | รหัสคำเชิญ |
| `workspace_id` | `UUID` | FK -> `workspaces.id` | Workspace ปลายทาง |
| `invite_code` | `VARCHAR(64)` | UNIQUE, NOT NULL | โค้ดหรือ Token สำหรับเข้าร่วม |
| `assigned_role_id` | `UUID` | FK -> `roles.id` | บทบาทที่จะได้รับเมื่อตอบรับ |
| `status` | `VARCHAR(20)` | NOT NULL | `PENDING`, `ACCEPTED`, `EXPIRED`, `REVOKED` |
| `expires_at` | `TIMESTAMPTZ` | NOT NULL | วันเวลาหมดอายุ (รอสรุปจำนวนวันใน Open Decisions) |

### 1.4 `plans`, `subscriptions`, `trials`, `usage_records` (Dev 1)
| Table / Column | Type | Description |
| :--- | :--- | :--- |
| `plans.code` | `VARCHAR(30)` | `FREE`, `PLUS`, `TEAM`, `BUSINESS` |
| `plan_prices.billing_cycle` | `VARCHAR(20)` | `MONTHLY`, `ANNUAL` |
| `plan_prices.amount_thb` | `NUMERIC(10,2)` | ราคาแพ็กเกจ (Free 0, Plus 100/ด., Team 249/ด.; ราคารายปีรอการยืนยัน) |
| `plan_entitlements.max_active_projects` | `INTEGER` | Free=1, Plus=3, Team=10 |
| `plan_entitlements.included_members` | `INTEGER` | Free=2, Plus=5, Team=10 (Owner นับเป็น 1 Seat ตามข้อเสนอ) |
| `subscriptions.status` | `VARCHAR(20)` | `TRIALING`, `ACTIVE`, `GRACE_PERIOD`, `EXPIRED`, `CANCELED` |
| `subscription_items.addon_seats` | `INTEGER` | จำนวน Additional Member ที่ซื้อเพิ่ม (20 บาท/คน/เดือน ตามข้อเสนอ) |
| `trials.ends_at` | `TIMESTAMPTZ` | วันสิ้นสุดช่วงทดลองใช้ Team 14 วัน |

### 1.5 `projects`, `workflows`, `tasks`, `task_reviews`, `time_logs` (Dev 2)
| Table / Column | Type | Description |
| :--- | :--- | :--- |
| `projects.id` | `UUID` | PK รหัสโปรเจกต์ |
| `projects.workspace_id` | `UUID` | FK -> `workspaces.id` (บังคับ Workspace Isolation) |
| `projects.project_key` | `VARCHAR(16)` | ตัวย่อสำหรับสร้าง Task Key เช่น `PROJ` |
| `projects.visibility` | `VARCHAR(20)` | `PRIVATE` หรือ `WORKSPACE` (ค่าเริ่มต้นรอการยืนยัน) |
| `tasks.task_key` | `VARCHAR(32)` | เช่น `PROJ-001` |
| `tasks.parent_task_id` | `UUID` | FK -> `tasks.id` (NULL สำหรับงานหลัก, มีค่าสำหรับ Sub-task) |
| `tasks.task_type` | `VARCHAR(50)` | ประเภทงานที่กำหนด (นิยามมาตรฐานอยู่ใน Open Decisions) |
| `tasks.priority` | `VARCHAR(20)` | `LOW`, `MEDIUM`, `HIGH`, `URGENT` |
| `tasks.complexity` | `VARCHAR(20)` | ระดับความซับซ้อน (นิยามมาตรฐานอยู่ใน Open Decisions) |
| `tasks.estimated_duration_hours` | `NUMERIC(8,2)` | เวลาที่ผู้ใช้ประเมิน |
| `tasks.started_at` | `TIMESTAMPTZ` | เวลาเริ่มดำเนินการจริง (ใช้คำนวณ Lead Time) |
| `tasks.completed_at` | `TIMESTAMPTZ` | เวลาที่งานเสร็จสิ้น (ใช้คำนวณ Lead Time) |
| `tasks.due_date` | `TIMESTAMPTZ` | กำหนดส่งของงาน |
| `task_reviews.decision` | `VARCHAR(30)` | `PENDING`, `APPROVED`, `CHANGES_REQUESTED` |
| `time_logs.effort_minutes` | `INTEGER` | เวลาลงมือทำงานจริง (Effort Time) |
| `task_status_history.entered_at` | `TIMESTAMPTZ` | เวลาเข้าสู่สถานะแต่ละขั้นของ Workflow |

---

## Part 2: AI / ML Feature & Label Dictionary (Dev 2)

| Field | Data Type | Source / Computation | Available At `T_predict`? | Leakage Risk |
| :--- | :--- | :--- | :---: | :--- |
| `task_type` | Categorical | `tasks.task_type` | Yes | Low |
| `priority` | Ordinal/Cat | `tasks.priority` | Yes | Low |
| `complexity` | Ordinal/Cat | `tasks.complexity` | Yes | Low |
| `estimated_duration_hours` | Float | `tasks.estimated_duration_hours` | Yes | Low |
| `subtask_count` | Integer | Count of subtasks at `T_predict` | Yes | Must snapshot at `T_predict` |
| `dependency_count` | Integer | Count of blocking dependencies at `T_predict` | Yes | Must snapshot at `T_predict` |
| `assignee_workload` | Integer | Active tasks assigned to assignee at `T_predict` | Yes | Must snapshot at `T_predict` (never use current count retroactively) |
| `workflow_stage` | Categorical | Current `workflow_statuses.name` at `T_predict` | Yes | Must snapshot at `T_predict` |
| `actual_lead_time_days` | Float | `(completed_at - started_at)` in calendar days | **NO (Target)** | **CRITICAL**: Never feed as feature |
| `effort_time_hours` | Float | `SUM(time_logs.effort_minutes) / 60` | **NO (Post-hoc)** | **CRITICAL**: Separate from Lead Time; never feed post-hoc totals into prediction |
| `delay_status` | Binary (`0/1`) | Derived per agreed Delay Label definition | **NO (Target)** | **CRITICAL**: Target label only |
| `is_synthetic` | Boolean | `TRUE` for synthetic benchmark rows, `FALSE` for real tasks | Metadata | Must filter cleanly in train/test reporting |
