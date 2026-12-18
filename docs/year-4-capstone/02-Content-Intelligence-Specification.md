# 2. Descriptive Analytics & Time-Tracking Intelligence Specification

> ปรับปรุงจากเอกสารเดิม (`Content Intelligence`) ให้สอดคล้องกับ **AI-Powered Project Management System** ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.1, 2.4 และ 10

---

## 1. บทบาทของ Descriptive Analytics ในระบบ

ก่อนนำข้อมูลเข้าสู่โมเดล Machine Learning ระบบต้องมี **Descriptive Analytics** ที่ถูกต้องและตรวจสอบได้เป็นฐาน เพื่อให้ผู้ใช้เข้าใจสถานการณ์ปัจจุบันของ Workspace และโปรเจกต์ และใช้ตรวจสอบคุณภาพข้อมูล (Data Quality) ก่อนฝึกโมเดล

---

## 2. ข้อมูลและตัวชี้วัดหลัก (Core Metrics)

### 2.1 การแยกเวลาทำงาน 3 มิติ (Time Metric Separation)
ระบบแยกเก็บและรายงานเวลา 3 ค่าออกจากกันอย่างชัดเจน:

1. **Estimated Duration (`estimated_duration_hours`)**: เวลาที่ผู้ใช้ประเมินไว้ก่อนหรือขณะวางแผนงาน
2. **Actual Lead Time (`actual_lead_time_days`)**: ระยะเวลาปฏิทินตั้งแต่ Task เริ่มต้น (`started_at`) จนเสร็จสิ้น (`completed_at`)
3. **Effort Time (`effort_time_hours`)**: ชั่วโมงลงมือทำงานจริงสะสมจากตาราง `time_logs`

### 2.2 ตัวชี้วัดระดับโปรเจกต์และทีม
- **Task Status Distribution**: จำนวนงานค้าง (`To Do`, `In Progress`, `In Review`, `Done`)
- **Schedule Adherence / Delay Rate**: สัดส่วนงานที่เสร็จช้ากว่ากำหนด (`due_date`) หรือมีสถานะเลยกำหนด (Overdue)
- **Stage Bottleneck Duration**: เวลาเฉลี่ยและค่ามัธยฐานที่ Task ค้างอยู่ในแต่ละ `workflow_statuses` คำนวณจาก `task_status_history`
- **Assignee Active Workload**: จำนวนงานที่กำลังดำเนินการของผู้รับผิดชอบ ณ ช่วงเวลานั้น
- **Estimation Variance**: ส่วนต่างระหว่างเวลาประเมิน (`Estimated`) กับเวลาจริง (`Lead Time` / `Effort Time`)

---

## 3. สถาปัตยกรรม Data Aggregation

```text
PostgreSQL (tasks, task_status_history, time_logs, task_reviews)
  -> FastAPI Analytics Service (Workspace-Scoped SQL Aggregations)
  -> JSON Summary Endpoints (/api/v1/projects/{id}/reports & dashboard)
  -> Recharts Visualization on Web Frontend
```

- ทุก Query ต้องกรองด้วย `workspace_id` และตรวจสอบสิทธิ์การเข้าถึง Project/Workspace ที่ Backend
- เก็บ Timestamp ใน PostgreSQL เป็น UTC (`TIMESTAMPTZ`) และแปลงเป็น Time Zone ของผู้ใช้ตอนแสดงผล
- ข้อมูลชุดนี้ถูกใช้ร่วมกับ `dataset_records` ใน Phase 3–4 เพื่อเตรียมข้อมูลเข้าสู่ AI 1 (Time Estimation) และ AI 2 (Delay Risk Prediction)
