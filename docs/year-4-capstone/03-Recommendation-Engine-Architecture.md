# 3. Workflow Recommendation & Bottleneck Analysis Architecture (AI 3)

> ปรับปรุงจากเอกสารเดิม (`Recommendation Engine`) เป็น **AI 3: Workflow Recommendation** ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.4

---

## 1. วัตถุประสงค์ของ AI 3

**AI 3: Workflow Recommendation** มุ่งเน้นการวิเคราะห์ขั้นตอนการทำงานในโปรเจกต์เพื่อหาจุดคอขวด (Bottleneck) ขั้นตอนที่ใช้เวลานานผิดปกติ หรือรูปแบบการส่งงานกลับแก้ไขซ้ำบ่อย แล้วเสนอแนวทางปรับปรุงกระบวนการทำงานโดย **อ้างอิงเหตุผลจากข้อมูลจริงที่ระบบมี**

---

## 2. แนวทางการออกแบบ (Rule-Based & Analytical Engine)

ตาม Blueprint ไม่จำเป็นต้องฝึกโมเดล ML แยกต่างหากสำหรับ AI 3 ในระยะแรก สามารถใช้ระบบกฎ (Heuristics) ร่วมกับการวิเคราะห์เชิงสถิติจาก `task_status_history`, `task_reviews` และ `time_logs` ภายในขอบเขตของ Workspace นั้น:

1. **Stage Dwell-Time Bottleneck Detection**:
   - คำนวณระยะเวลาค้างในแต่ละสถานะ Workflow (`entered_at` ถึง `exited_at`)
   - แจ้งเตือนเมื่อสถานะใดมีค่าเฉลี่ยหรือ P75 สูงกว่าเกณฑ์เมื่อเทียบกับขั้นตอนอื่นในโปรเจกต์เดียวกัน (เช่น งานค้างที่ขั้น `In Review` เฉลี่ย 4.2 วัน คิดเป็น 55% ของ Lead Time ทั้งหมด)
2. **Rework / Revision Loop Frequency**:
   - วิเคราะห์อัตราการเกิด `CHANGES_REQUESTED` ต่อ Task Type หรือ Project
   - เสนอแนะให้ปรับ Checklist ก่อนส่งตรวจหรือแบ่ง Sub-task หากอัตราส่งกลับแก้ไขสูงเกินเกณฑ์
3. **Workload Imbalance & Delay Correlation**:
   - ตรวจจับกรณีที่ Assignee มี Active Tasks เกินค่าเฉลี่ยของทีมร่วมกับความเสี่ยงล่าช้าสูงจาก AI 2
   - เสนอให้ `Project Manager` พิจารณากระจายงานหรือปรับ Due Date (หมายเหตุ: **ไม่ทำ Automatic Task Assignment** ตามขอบเขต Out-of-Scope)

---

## 3. รูปแบบคำแนะนำที่อธิบายเหตุผลได้ (Explainable Output)

```json
{
  "project_id": "proj_01",
  "recommendations": [
    {
      "category": "WORKFLOW_BOTTLENECK",
      "stage": "In Review",
      "severity": "HIGH",
      "summary": "Review stage accounts for 52% of total task lead time.",
      "evidence": {
        "avg_stage_days": 3.8,
        "sample_tasks": 24,
        "changes_requested_rate": 0.33
      },
      "suggested_action": "Assign a backup reviewer or split large tasks into smaller subtasks before review."
    }
  ]
}
```

- ให้สิทธิ์เรียกดู `GET /api/v1/ai/recommendations` เฉพาะผู้มีสิทธิ์ระดับ `Workspace Owner`, `Workspace Admin` หรือ `Project Manager` ของโปรเจกต์นั้น
- คำนวณข้อมูลเฉพาะภายใน `workspace_id` เดียวกัน ไม่นำสถิติของ Workspace อื่นมาปะปน
