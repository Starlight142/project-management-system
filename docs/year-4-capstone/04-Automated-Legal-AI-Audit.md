# 4. Delay Risk Prediction & Data Leakage Governance (AI 2)

> ปรับปรุงจากเอกสารเดิม (`Automated Legal AI Audit` ซึ่งโมดูล Legal ถูกลบถาวรแล้ว) ให้เป็น **AI 2: Delay Risk Prediction** และกรอบกำกับดูแลข้อมูล ML ตาม [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.4 และ 10

---

## 1. วัตถุประสงค์ของ AI 2

**AI 2: Delay Risk Prediction** ใช้เทคนิค Classification ในการจำแนกความเสี่ยงที่ Task จะล่าช้า (Delay Risk Level / Probability) พร้อมแสดงปัจจัยประกอบที่เกี่ยวข้อง เพื่อช่วยให้ผู้รับผิดชอบและ Project Manager วางแผนรับมือก่อนถึงกำหนดส่ง

---

## 2. มาตรการป้องกัน Data Leakage (Non-Negotiable ML Governance)

การทำนายความเสี่ยงความล่าช้าจะไร้ความหมายเชิงวิชาการหากนำข้อมูลที่เกิดขึ้นหลังเวลาทำนาย (`T_predict`) เข้ามาเป็น Feature ระบบจึงบังคับใช้กฎควบคุมดังนี้:

1. **Point-in-Time Snapshot (`T_predict`)**:
   - ใช้เฉพาะ Feature ที่ทราบค่าแล้ว ณ เวลาที่ทำนาย ได้แก่ `task_type`, `priority`, `complexity`, `estimated_duration_hours`, `subtask_count`, `dependency_count`, `assignee_workload` (ณ เวลานั้น) และ `workflow_stage` (ณ เวลานั้น)
   - **ห้ามเด็ดขาด**: `completed_at`, `actual_lead_time_days`, ยอดรวม `effort_time` หลังจบงาน, จำนวนรอบ `CHANGES_REQUESTED` ที่เกิดขึ้นหลัง `T_predict`
2. **Chronological Train / Validation / Test Split**:
   - แบ่งข้อมูลตามลำดับเวลา (ไม่ Random Shuffle ข้ามอนาคต) เพื่อให้การประเมินสะท้อนการใช้งานจริง
3. **Real vs Synthetic Separation**:
   - แยกระเบียนข้อมูลสังเคราะห์ (`is_synthetic = True`) ออกจากข้อมูลจริง (`is_synthetic = False`) ห้ามนำข้อมูลสังเคราะห์มาปนในชุด Test set ที่ใช้รายงานผลจริง
4. **Workspace Consent & Isolation**:
   - ห้ามนำข้อมูลข้าม Workspace มา Train รวมกันโดยไม่มีนโยบายความยินยอมและความเป็นส่วนตัวที่กำหนดไว้อย่างชัดเจน

---

## 3. โมเดลและเกณฑ์ประเมิน (Classification Pipeline)

- **Baseline Classifier**: เปรียบเทียบกับ Majority / Stratified Baseline เสมอ
- **Candidate Models**: Logistic Regression, Random Forest Classifier (`scikit-learn`)
- **Metrics**: `Precision`, `Recall`, `F1-score`, `ROC-AUC` หรือ `PR-AUC` (เลือกใช้ให้เหมาะกับสัดส่วน Class Imbalance)
- **Open Research Decisions**: นิยามเป็นทางการของ `Delay Label` (เช่น เสร็จหลัง `due_date` หรือเกิน `estimated_duration`) และนโยบาย Privacy ข้าม Workspace ต้องได้รับการยืนยันใน [ai-research-methodology.md](../ai-research-methodology.md) ก่อนเริ่ม Training รอบสุดท้าย
