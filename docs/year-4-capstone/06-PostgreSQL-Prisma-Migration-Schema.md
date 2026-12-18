# 6. PostgreSQL, SQLAlchemy & Alembic Migration Blueprint

> ปรับปรุงจากเอกสารเดิม (`PostgreSQL & Prisma ORM Migration`) ให้สอดคล้องกับ Tech Stack จริงใน [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 4.2, 4.3 และ 8 (**Python + FastAPI + SQLAlchemy + Alembic + PostgreSQL**; ยกเลิก Node.js / Prisma และแยกระบบเดิม MongoDB ใน `master/` เป็น Legacy Reference)

---

## 1. แนวทางการจัดการ Schema และ Migration

- **Database Engine**: PostgreSQL (รันผ่าน `docker-compose.yml` ในการพัฒนา)
- **ORM & Validation**: SQLAlchemy 2.x Declarative Models + Pydantic v2 Schemas
- **Migration Tool**: Alembic (`backend/alembic/versions/`)
- **กฎการทำงานร่วมกัน (Dev 1 & Dev 2)**:
  - ทุกการเปลี่ยน Schema ต้องทำผ่าน Alembic Migration ห้ามแก้ตารางบน PostgreSQL ด้วยมือ
  - ประสานงานลำดับ Revision ก่อนสร้างไฟล์ Migration ทุกครั้ง (ดู [SHARED-CONTRACT-AND-HANDOFF.md](../team/SHARED-CONTRACT-AND-HANDOFF.md))

---

## 2. ขอบเขตโมเดล SQLAlchemy แยกตาม Ownership

### 2.1 Platform, Workspace, RBAC & Subscription (`Dev 1`)
- `users`, `workspaces` (`SOLO` | `TEAM`), `workspace_members`, `roles`, `permissions`, `role_permissions`, `invitations`
- `plans`, `plan_prices`, `plan_entitlements`, `subscriptions`, `subscription_items`, `trials`, `invoices`, `payments`, `usage_records`

### 2.2 Project, Task, Review, Notification & AI (`Dev 2`)
- `projects`, `project_members`, `workflows`, `workflow_statuses`, `tasks`, `task_dependencies`, `task_status_history`
- `comments`, `task_reviews`, `task_attachments`, `activity_logs`, `time_logs`, `notifications`, `project_milestones`, `project_templates`
- `dataset_records`, `ai_model_versions`, `model_evaluations`, `ai_predictions`

---

## 3. ตัวอย่างโครงสร้าง Model หลัก (SQLAlchemy Conceptual Snippet)

```python
class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id"), index=True)
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), index=True)
    parent_task_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("tasks.id"), nullable=True)
    task_key: Mapped[str] = mapped_column(String(32), index=True)  # e.g. PROJ-001
    title: Mapped[str] = mapped_column(String(255))
    task_type: Mapped[str] = mapped_column(String(50))
    priority: Mapped[str] = mapped_column(String(20))
    complexity: Mapped[str] = mapped_column(String(20))
    status_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workflow_statuses.id"))
    assignee_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    estimated_duration_hours: Mapped[float | None] = mapped_column(Numeric(8, 2), nullable=True)
    due_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    archived_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
```

---

## 4. ความสัมพันธ์กับฐานข้อมูลเดิมใน `master/`

- ฐานข้อมูล MongoDB `content_management` ใน `master/` ใช้สำหรับอ้างอิงระบบ Draftly v1 เท่านั้น
- ระบบใหม่เริ่มต้น Schema บน PostgreSQL ตั้งแต่ Phase 0 โดยใช้ Alembic และข้อมูล Seed ใหม่ใน `database/seed/` ไม่มีการย้ายข้อมูล Production จาก `content_management`
