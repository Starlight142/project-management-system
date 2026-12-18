# 5. Sequence Diagrams — AI-Powered Project Management System

> แผนภาพลำดับขั้นตอนการทำงานข้ามชั้น Web Frontend, FastAPI Backend, PostgreSQL และ ML Module  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

## Sequence 1: Task Review, Changes Requested / Approval & Notification

```mermaid
sequenceDiagram
    actor Member
    actor Reviewer
    participant Web as React Web App
    participant API as FastAPI (review module)
    participant Notif as Notification Service
    participant DB as PostgreSQL

    Member->>Web: Submit task for review + link
    Web->>API: POST /api/v1/tasks/{id}/submit-review
    API->>DB: Verify workspace & project permission
    API->>DB: Create pending TaskReview & ActivityLog
    API->>Notif: Emit REVIEW_SUBMITTED event
    Notif->>DB: Insert In-App Notification for reviewer
    API-->>Web: 201 Created

    Reviewer->>Web: Inspect deliverable & submit decision
    Web->>API: POST /api/v1/tasks/{id}/reviews
    API->>DB: Verify reviewer role permission
    API->>DB: Save decision (APPROVED or CHANGES_REQUESTED)
    Note over API,DB: APPROVED does not auto-set Done unless workflow configures it
    API->>Notif: Emit decision notification to assignee
    API-->>Web: 201 Created
```

---

## Sequence 2: Workspace Invitation & Backend Seat Limit Enforcement

```mermaid
sequenceDiagram
    actor Owner as Workspace Owner
    actor Invitee
    participant API as FastAPI (invitation & subscription)
    participant Notif as Notification Service
    participant DB as PostgreSQL

    Owner->>API: POST /api/v1/workspaces/{id}/invitations
    API->>DB: Check Owner/Admin role & current Seat Entitlement
    alt Seat Limit Reached
        API-->>Owner: 409 Conflict (Upgrade or Add Seat required)
    else Seats Available
        API->>DB: Insert Invitation (status=PENDING)
        API->>Notif: Emit INVITATION_CREATED
        API-->>Owner: 201 Invite Link/Code
    end

    Invitee->>API: POST /api/v1/invitations/accept
    API->>DB: Verify code, not expired, & re-check Seat Limit
    API->>DB: Insert WorkspaceMember & update Invitation=ACCEPTED
    API->>Notif: Emit INVITATION_ACCEPTED
    API-->>Invitee: 200 Joined Workspace
```

---

## Sequence 3: AI Time Estimation & Delay Risk Prediction

```mermaid
sequenceDiagram
    actor User
    participant Web as React Web App
    participant API as FastAPI (ai module)
    participant DB as PostgreSQL
    participant ML as scikit-learn joblib Model

    User->>Web: Request AI estimate & delay risk
    Web->>API: POST /api/v1/ai/estimate & /delay-risk
    API->>DB: Verify workspace & project permission
    API->>DB: Read ONLY pre-prediction features at T_predict
    API->>ML: Predict Lead Time & Delay Probability
    ML-->>API: Predicted Lead Time, Risk Level, Top Factors
    API->>DB: Log AIPrediction & model_version_id
    API-->>Web: 200 JSON Prediction Result
```
