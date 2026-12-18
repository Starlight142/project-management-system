# API Contract Specification (api-contract.md)

> สัญญา REST API v1 (`/api/v1/*`) และ Cross-Module Event Contracts สำหรับ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md) Section 13)

---

## 1. Global API Conventions

- **Base URL**: `/api/v1`
- **Format**: JSON (`application/json`, UTF-8)
- **Authentication**: Bearer JWT Token หรือ HttpOnly Session Cookie (กำหนดแนวทางเดียวใน Phase 0)
- **Workspace Context & Guard**: ทุก Endpoint ภายใต้ Workspace ต้องตรวจสอบสิทธิ์การเข้าถึง Workspace, Role Permission และ Subscription Entitlement บน Backend ทุกครั้ง
- **Standard Error Envelope**:
  ```json
  {
    "detail": "Human-readable error message",
    "code": "FORBIDDEN_WORKSPACE_ACCESS"
  }
  ```
- **HTTP Status Codes**: `200 OK`, `201 Created`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `409 Conflict` (เช่น Exceeds Seat/Project Limit หรือ Invalid Workflow Transition), `422 Unprocessable Entity`

---

## 2. REST Endpoints Matrix

### 2.1 Authentication, Workspace, Members & Invitations (Owner: Dev 1)

| Method | Endpoint | Purpose | Auth / RBAC Scope |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/register` | สมัครสมาชิกบัญชีใหม่ | Public |
| `POST` | `/api/v1/auth/login` | เข้าสู่ระบบและรับ Token/Session | Public |
| `GET` | `/api/v1/workspaces` | ดูรายการ Workspace ที่ผู้ใช้เป็นสมาชิก | Authenticated |
| `POST` | `/api/v1/workspaces` | สร้าง Workspace ใหม่ (`SOLO` หรือ `TEAM`) | Authenticated |
| `GET` | `/api/v1/workspaces/{id}/members` | ดูรายชื่อสมาชิกและบทบาทใน Workspace | Workspace Member |
| `POST` | `/api/v1/workspaces/{id}/invitations` | สร้าง Invite Link/Code (ตรวจ Seat Limit ก่อนออกคำเชิญ) | `Workspace Owner`, `Workspace Admin` |
| `POST` | `/api/v1/invitations/accept` | ตอบรับคำเชิญด้วย Token/Code (ตรวจวันหมดอายุ & Seat Limit) | Authenticated |

### 2.2 Subscription & Billing Simulation (Owner: Dev 1)

| Method | Endpoint | Purpose | Auth / RBAC Scope |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/subscriptions/current` | ดูสถานะแพ็กเกจปัจจุบัน, Trial, โควตา Active Projects & Seats | Workspace Member |
| `POST` | `/api/v1/subscriptions/upgrade` | เปลี่ยนแพ็กเกจ / รอบบิล / เพิ่ม Additional Member (Simulation) | `Workspace Owner` |
| `GET` | `/api/v1/subscriptions/invoices` | ดูประวัติใบแจ้งหนี้และการจำลองชำระเงิน | `Workspace Owner`, `Workspace Admin` |

### 2.3 Notifications (Owner: Dev 2 — Shared Event Contract)

| Method | Endpoint | Purpose | Auth / RBAC Scope |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/notifications` | ดึงรายการแจ้งเตือน In-App ของผู้ใช้ (กรองตาม Workspace) | Authenticated (Own notifications only) |
| `PATCH` | `/api/v1/notifications/{id}/read` | ทำเครื่องหมายว่าอ่านแล้ว | Notification Owner |

### 2.4 Projects, Tasks, Review & Time Tracking (Owner: Dev 2)

| Method | Endpoint | Purpose | Auth / RBAC Scope |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/projects` | สร้าง Project ใหม่ (ตรวจ Active Project Entitlement Limit) | `Workspace Owner`, `Workspace Admin` |
| `GET` | `/api/v1/projects` | ดูรายการ Project ที่ผู้ใช้มีสิทธิ์เข้าถึงใน Workspace | Workspace / Project Member |
| `POST` | `/api/v1/tasks` | สร้าง Task หรือ Sub-task (สร้าง Key เช่น `PROJ-001`) | `Workspace Owner`, `Workspace Admin`, `Project Manager`, `Member` |
| `PATCH` | `/api/v1/tasks/{id}` | แก้ไขข้อมูล Task หรือเปลี่ยนสถานะบน Kanban (ตรวจ Workflow transition) | Authorized Project Role (ไม่รวม `Viewer`) |
| `POST` | `/api/v1/tasks/{id}/submit-review` | ส่ง Task เข้าสู่ขั้นตอนตรวจสอบ | Assignee / `Member` / `Project Manager` |
| `POST` | `/api/v1/tasks/{id}/reviews` | บันทึกผลตรวจสอบ (`APPROVED` / `CHANGES_REQUESTED`) และความเห็น | Authorized Reviewer (`Project Manager` / Designated Reviewer) |
| `POST` | `/api/v1/tasks/{id}/attachments` | แนบลิงก์ส่งมอบหรือไฟล์ประกอบงาน (ถ้ารองรับ) | Authorized Project Role (ไม่รวม `Viewer`) |
| `POST` | `/api/v1/tasks/{id}/time-logs` | บันทึกเวลาทำงานจริง (`Effort Time`) | Authorized Project Role (ไม่รวม `Viewer`) |

### 2.5 AI Intelligence & Analytics (Owner: Dev 2)

| Method | Endpoint | Purpose | Auth / RBAC Scope |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/ai/estimate` | ทำนาย Lead Time ของ Task จาก Feature ณ เวลาที่เรียก | Authorized Project Role |
| `POST` | `/api/v1/ai/delay-risk` | ประเมินระดับความเสี่ยงที่จะล่าช้าและปัจจัยประกอบ (Anti-Leakage) | Authorized Project Role |
| `GET` | `/api/v1/ai/recommendations` | ดึงคำแนะนำปรับปรุง Workflow และจุดคอขวดของโปรเจกต์ | `Workspace Owner`, `Workspace Admin`, `Project Manager` |

---

## 3. Sample Payloads & Cross-Module Contracts

### 3.1 Review Submission & Decision (`POST /api/v1/tasks/{id}/reviews`)
```json
// Request
{
  "decision": "CHANGES_REQUESTED",
  "comment": "Please add integration test coverage before closing."
}
// Response 201
{
  "id": "rev_101",
  "task_id": "task_42",
  "reviewer_id": "usr_05",
  "decision": "CHANGES_REQUESTED",
  "task_status_after": "IN_REVIEW",
  "reviewed_at": "2027-04-12T09:30:00Z"
}
```
*หมายเหตุ: การอนุมัติ (`APPROVED`) ไม่เปลี่ยนสถานะ Task เป็น `Done` โดยอัตโนมัติ เว้นแต่ Workflow ของโปรเจกต์นั้นกำหนดไว้*

### 3.2 AI Estimation & Delay Risk (`POST /api/v1/ai/estimate` & `/delay-risk`)
```json
// Request (Only features known at prediction time T_predict)
{
  "task_id": "task_42",
  "task_type": "FEATURE",
  "priority": "HIGH",
  "complexity": "MEDIUM",
  "estimated_duration_hours": 8.0,
  "subtask_count": 2,
  "dependency_count": 1,
  "assignee_active_workload": 4,
  "workflow_stage": "TODO"
}
// Response 200
{
  "task_id": "task_42",
  "predicted_lead_time_days": 3.4,
  "delay_risk_level": "MEDIUM",
  "delay_probability": 0.48,
  "top_factors": ["assignee_active_workload", "dependency_count"],
  "model_version": "rf_v1.0"
}
```

### 3.3 Internal Notification Event Contract (Dev 1 -> Dev 2)
```python
class NotificationEvent(BaseModel):
    workspace_id: UUID
    recipient_user_ids: list[UUID]
    event_type: Literal[
        "TASK_ASSIGNED", "MENTIONED", "REVIEW_SUBMITTED",
        "CHANGES_REQUESTED", "TASK_UPDATED", "DUE_SOON", "OVERDUE",
        "INVITATION_CREATED", "INVITATION_ACCEPTED", "TRIAL_EXPIRING", "SUBSCRIPTION_CHANGED"
    ]
    entity_type: str
    entity_id: UUID
    message: str
```
