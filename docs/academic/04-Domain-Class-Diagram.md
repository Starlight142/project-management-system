# 4. Domain Class Diagram — AI-Powered Project Management System

> แผนภาพคลาสเชิงโดเมน (Domain Class Diagram) ครอบคลุม 4 กลุ่ม Entity หลักตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 8  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

```mermaid
classDiagram
    class User {
        +UUID id
        +String email
        +String fullName
        +Boolean isPlatformAdmin
    }
    class Workspace {
        +UUID id
        +String name
        +WorkspaceType type
        +UUID ownerId
        +DateTime archivedAt
    }
    class WorkspaceMember {
        +UUID id
        +UUID workspaceId
        +UUID userId
        +UUID roleId
        +MemberStatus status
    }
    class Invitation {
        +UUID id
        +UUID workspaceId
        +String inviteCode
        +InvitationStatus status
        +DateTime expiresAt
    }
    class Subscription {
        +UUID id
        +UUID workspaceId
        +UUID planId
        +BillingCycle cycle
        +SubscriptionStatus status
        +Int addonSeats
    }
    class Project {
        +UUID id
        +UUID workspaceId
        +String projectKey
        +String name
        +Visibility visibility
    }
    class Workflow {
        +UUID id
        +UUID projectId
        +String name
    }
    class Task {
        +UUID id
        +UUID projectId
        +UUID parentTaskId
        +String taskKey
        +String taskType
        +Priority priority
        +Complexity complexity
        +Float estimatedDurationHours
        +DateTime dueDate
        +DateTime startedAt
        +DateTime completedAt
    }
    class TaskReview {
        +UUID id
        +UUID taskId
        +UUID reviewerId
        +ReviewDecision decision
        +String comment
        +DateTime reviewedAt
    }
    class TimeLog {
        +UUID id
        +UUID taskId
        +UUID userId
        +Int effortMinutes
        +DateTime loggedAt
    }
    class Notification {
        +UUID id
        +UUID workspaceId
        +UUID recipientId
        +String eventType
        +Boolean isRead
    }
    class AIModelVersion {
        +UUID id
        +String modelName
        +String targetMetric
        +String artifactPath
    }
    class AIPrediction {
        +UUID id
        +UUID taskId
        +UUID modelVersionId
        +Float predictedLeadTimeDays
        +String delayRiskLevel
        +DateTime predictedAt
    }

    User "1" --> "*" WorkspaceMember : joins
    Workspace "1" --> "*" WorkspaceMember : contains
    Workspace "1" --> "*" Invitation : issues
    Workspace "1" --> "1..*" Subscription : billed by
    Workspace "1" --> "*" Project : owns
    Workspace "1" --> "*" Notification : scopes
    Project "1" --> "1..*" Workflow : defines
    Project "1" --> "*" Task : tracks
    Task "0..1" --> "*" Task : subtasks
    Task "1" --> "*" TaskReview : reviewed in
    Task "1" --> "*" TimeLog : effort logs
    Task "1" --> "*" AIPrediction : predicted by
    AIModelVersion "1" --> "*" AIPrediction : generates
```
