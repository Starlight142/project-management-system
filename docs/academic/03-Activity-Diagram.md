# 3. Activity Diagram — AI-Powered Project Management System

> แผนภาพกิจกรรม (Swimlane Activity Flows) สำหรับกระบวนการทำงานหลัก 3 ชุดตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md)  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

## Flow 1: Task Lifecycle, Review & Approval Loop

```mermaid
flowchart TD
    subgraph Member["Member / Assignee"]
        A1["Start Task & Log Time (Effort)"]
        A2["Attach Deliverable Link & Submit Review"]
        A3["Revise Task per Review Comment"]
    end
    subgraph Backend["FastAPI Backend"]
        B1["Record task_status_history (started_at)"]
        B2["Validate Permission & Create TaskReview"]
        B3["Emit REVIEW_SUBMITTED Notification"]
        B4{"Decision?"}
        B5["Emit CHANGES_REQUESTED Notification"]
        B6["Record Approval (Check Workflow Done Rule)"]
    end
    subgraph Reviewer["Project Manager / Reviewer"]
        C1["Inspect Deliverable & Write Comment"]
    end

    A1 --> B1 --> A2 --> B2 --> B3 --> C1 --> B4
    B4 -->|CHANGES_REQUESTED| B5 --> A3 --> A2
    B4 -->|APPROVED| B6
```

---

## Flow 2: Workspace Invitation & Subscription Seat Enforcement

```mermaid
flowchart TD
    O1["Owner/Admin Creates Invite (Link or Code)"]
    S1["Backend Checks Workspace Role & Seat Limit"]
    S2{"Seats Available?"}
    S3["Reject (409 Seat Limit Reached) / Prompt Add-on"]
    S4["Create Pending Invitation & Emit Event"]
    U1["Invitee Submits Code / Link"]
    S5["Backend Checks Expiry, Status & Seat Limit"]
    S6["Add WorkspaceMember & Mark ACCEPTED"]

    O1 --> S1 --> S2
    S2 -->|No| S3
    S2 -->|Yes| S4 --> U1 --> S5 --> S6
```

---

## Flow 3: AI Prediction Request (Anti-Data-Leakage Flow)

```mermaid
flowchart TD
    P1["User Requests AI Estimate / Delay Risk"]
    P2["FastAPI Checks Auth, Workspace & Project Access"]
    P3["Snapshot Pre-Prediction Features at T_predict"]
    P4["Exclude All Post-Prediction Fields"]
    P5["Run joblib scikit-learn Model on Backend"]
    P6["Store AIPrediction & Return Estimate + Risk Factors"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```
