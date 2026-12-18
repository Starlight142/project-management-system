# 09. Deployment Diagram — AI-Powered Project Management System

> สถาปัตยกรรมโครงสร้างการติดตั้งระบบแบบ **Modular Monolith** ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 4 และ 5  
> *หมายเหตุ: แผนภาพ `.drawio`/`.png` เดิมใน `docs/academic/diagrams/` เป็นเวอร์ชัน Draftly v1 (Legacy)*

---

## 1. Deployment Architecture Diagram (Mermaid)

```mermaid
flowchart TB
    subgraph Clients["Client Layer"]
        Browser["Web Browser\nDesktop & Mobile Responsive\nReact + Vite + TypeScript"]
        Expo["Future Mobile App\nReact Native + Expo\n(Post-Web Phase)"]
    end

    subgraph AppServer["Application Tier (Modular Monolith)"]
        FastAPI["FastAPI Server (Python)\n/api/v1/* REST API\nAuth, RBAC, Workspace, Subscription\nProject, Task, Workflow, Review, Tracking"]
        ML["Embedded ML Module\nscikit-learn + pandas + joblib\nsaved_models/*.joblib"]
    end

    subgraph DataTier["Data Tier"]
        PG[("PostgreSQL\nSQLAlchemy ORM + Alembic\nDocker Compose in Dev")]
    end

    Browser -->|HTTPS REST JSON| FastAPI
    Expo -.->|HTTPS REST JSON| FastAPI
    FastAPI <-->|Internal Python Call| ML
    FastAPI <-->|SQL / Connection Pool| PG
```

---

## 2. รายละเอียด Node และ Environment

1. **Web Client (`frontend/`)**:
   - พัฒนาด้วย React + Vite + TypeScript (Dev Server Port `5173`, Production build เป็น Static Assets)
2. **Backend & ML Node (`backend/`)**:
   - รัน FastAPI ด้วย Uvicorn (Port `8000`, Swagger UI `/docs`)
   - โหลดโมเดล `.joblib` จาก `backend/app/modules/ai/saved_models/` ภายใน Backend เท่านั้น ไม่เปิดให้ Client เข้าถึงไฟล์โมเดลโดยตรง
3. **Database Node (`PostgreSQL`)**:
   - พัฒนาในเครื่องด้วย Docker Compose (`docker-compose.yml`) และควบคุม Schema ด้วย Alembic Migrations
4. **No Desktop Binary / Future Mobile**:
   - ไม่พัฒนา Desktop Application; Mobile App (React Native + Expo) จะเชื่อมต่อ REST API ชุดเดียวกับ Web หลัง Web เสถียร
