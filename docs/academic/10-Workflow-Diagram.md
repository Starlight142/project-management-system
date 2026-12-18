# 10. Workflow Diagram — Configurable Task & Review State Machine

> แผนภาพสถานะการทำงานของ Task และกระบวนการตรวจสอบงาน (Review & Approval) ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.1 และ 2.3  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

## 1. Task Workflow State Machine (Configurable Per Project)

```mermaid
stateDiagram-v2
    [*] --> Todo: Create Task (PROJ-001)
    Todo --> InProgress: Start Work (record started_at)
    InProgress --> InReview: Submit for Review
    InReview --> InProgress: Changes Requested (Revision)
    InReview --> Done: Transition per Workflow Rule
    InProgress --> Done: Direct Completion (if workflow allows)
    Done --> InProgress: Reopen Task
    Done --> [*]: Archive
```

---

## 2. Review & Approval State Machine (Decoupled from Task Status)

ตาม Blueprint ข้อกำหนด Section 2.3:
- **การอนุมัติ (`APPROVED`) ไม่เท่ากับการเปลี่ยนสถานะเป็น `Done` โดยอัตโนมัติ** เว้นแต่ Workflow ของโปรเจกต์นั้นกำหนดไว้โดยเฉพาะ
- ทุกการเปลี่ยนสถานะจะถูกบันทึกลง `task_status_history` (เพื่อคำนวณระยะเวลาแต่ละขั้นตอนและหา Bottleneck ใน AI 3) และ `task_reviews` (บันทึกผู้ตรวจสอบ ผลตรวจ ความเห็น และเวลา)

```mermaid
stateDiagram-v2
    [*] --> PendingReview: POST /tasks/{id}/submit-review
    PendingReview --> ChangesRequested: Reviewer Requests Changes
    PendingReview --> Approved: Reviewer Approves Deliverable
    ChangesRequested --> PendingReview: Assignee Resubmits
    Approved --> [*]: Logged (Done only if project workflow rule specifies)
```
