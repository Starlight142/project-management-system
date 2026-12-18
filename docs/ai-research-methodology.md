# AI Research Methodology (ai-research-methodology.md)

> ระเบียบวิธีวิจัย Machine Learning สำหรับ **AI-Powered Project Management System** (อ้างอิง [PROJECT-BLUEPRINT.md](./PROJECT-BLUEPRINT.md) Section 2.4, 10, 14.2, 16)

---

## 1. Research Questions (คำถามวิจัย)

- **RQ1**: Machine Learning สามารถทำนายระยะเวลาการทำงานของ Task (`Lead Time`) จากคุณลักษณะของงานและข้อมูลในอดีตได้แม่นยำเพียงใด?
- **RQ2**: Machine Learning สามารถจำแนกความเสี่ยงที่ Task จะล่าช้า (`Delay Risk`) ได้มีประสิทธิภาพเพียงใด?
- **RQ3**: การนำผลวิเคราะห์และคำแนะนำจาก AI มาแสดงในระบบช่วยสนับสนุนการวางแผนและการตัดสินใจของผู้ใช้ได้หรือไม่?

---

## 2. AI Capabilities Scope

### AI 1: Task Time Estimation (Regression)
- ทำนาย `Lead Time` ที่งานน่าจะใช้
- เปรียบเทียบเวลาที่ผู้ใช้ประเมิน (`Estimated Duration`) กับค่าที่โมเดลทำนาย (`Predicted Lead Time`)
- เปรียบเทียบค่าทำนายกับเวลาที่เกิดขึ้นจริง (`Actual Lead Time`)

### AI 2: Delay Risk Prediction (Classification)
- จำแนกความเสี่ยงที่ Task จะล่าช้า พร้อมแสดงระดับความเสี่ยงและปัจจัยที่เกี่ยวข้อง
- **กฎเหล็ก Anti-Data-Leakage**: ใช้เฉพาะ Feature ที่ทราบ ณ เวลาที่ทำการทำนาย (`T_predict`) เท่านั้น

### AI 3: Workflow Recommendation (Analytical / Rule-Based)
- วิเคราะห์ขั้นตอน Workflow ที่ใช้เวลานานหรือเป็นคอขวดจาก `task_status_history`
- เสนอแนวทางปรับปรุงลำดับหรือกระบวนการทำงาน พร้อมคำอธิบายเหตุผลที่อ้างอิงข้อมูลจริงในระบบ (ไม่จำเป็นต้องฝึกโมเดล ML แยก)

---

## 3. Feature Engineering & Metric Separation

| Feature / Target | คำอธิบาย | เวลาที่ทราบค่า |
| :--- | :--- | :--- |
| `task_type` | ประเภทงาน (ต้องกำหนดนิยามมาตรฐานใน Open Decisions) | ก่อนเริ่ม/ณ เวลาทำนาย |
| `priority` | ระดับความสำคัญ | ณ เวลาทำนาย |
| `complexity` | ความซับซ้อนของงาน (ต้องกำหนดนิยามมาตรฐาน) | ณ เวลาทำนาย |
| `estimated_duration` | เวลาที่ผู้ใช้ประเมินไว้ | ณ เวลาทำนาย |
| `subtask_count` | จำนวน Sub-task ที่มี ณ เวลาทำนาย | ณ เวลาทำนาย |
| `dependency_count` | จำนวนงานที่ต้องรอ ณ เวลาทำนาย | ณ เวลาทำนาย |
| `workload` | ภาระงานของผู้รับผิดชอบ ณ เวลาทำนาย (นับเฉพาะงานที่ Active ในเวลานั้น) | ณ เวลาทำนาย |
| `workflow_stage` | ขั้นตอน Workflow ปัจจุบัน ณ เวลาทำนาย | ณ เวลาทำนาย |
| `actual_lead_time` | **Target (Regression)**: วันปฏิทินตั้งแต่เริ่มงานจนเสร็จสิ้น | หลังจบงานเท่านั้น (ห้ามใช้เป็น Feature) |
| `effort_time` | ชั่วโมงทำงานจริงรวมจาก `time_logs` (แยกจาก Lead Time) | สะสมระหว่างทำ/หลังจบงาน |
| `delay_status` | **Target (Classification)**: สถานะล่าช้าตามนิยาม Delay Label | หลังจบงาน/พ้นกำหนดส่งเท่านั้น |

**ข้อสำคัญ**: ต้องแยก `Actual Lead Time` ออกจาก `Effort Time` เสมอ เนื่องจากจำนวนวันปฏิทินตั้งแต่เริ่มจนจบงานไม่เท่ากับชั่วโมงที่ลงมือทำงานจริง

---

## 4. Candidate Models & Evaluation Metrics

### 4.1 Regression (Task Time Estimation)
- **Baseline**: Dummy / Median / Mean Regressor
- **Models**: Linear Regression, Random Forest Regressor, Gradient Boosting Regressor
- **Metrics**: `MAE`, `RMSE`, `R-squared (R2)`

### 4.2 Classification (Delay Risk Prediction)
- **Baseline**: Dummy / Majority-Class / Stratified Baseline Classifier
- **Models**: Logistic Regression, Random Forest Classifier
- **Metrics**: `Precision`, `Recall`, `F1-score`, `ROC-AUC` หรือ `PR-AUC` (เลือกให้เหมาะกับสมดุลข้อมูล/Class Imbalance)

*หมายเหตุ: ไม่จำเป็นต้องนำทุกโมเดลขึ้น Production ให้ทดลองเปรียบเทียบและเลือกโมเดลที่เหมาะสมที่สุดตามผลประเมิน*

---

## 5. Data Collection, Validation & Research Ethics

1. **Timing**: เริ่มเก็บข้อมูลทันทีเมื่อ Phase 2 (Task และ Time Tracking) ใช้งานได้ ไม่รอจนระบบเสร็จทั้งหมด
2. **Planning Target**: ตั้งเป้าหมายเบื้องต้น **300–500 Task Records** สำหรับวางแผนการเก็บข้อมูล (ไม่ใช่ตัวเลขขั้นต่ำที่รับประกันคุณภาพโมเดล)
3. **Data Cleaning**: ตรวจสอบ Missing Values, Outliers และความสอดคล้องของ Timestamp ก่อนเทรน
4. **Time-Aware Splitting**: แบ่ง Train / Validation / Test โดยคำนึงถึงลำดับเวลา (`chronological split`) เพื่อไม่ให้ข้อมูลอนาคตรั่วไหลเข้าสู่ชุดฝึก
5. **Real vs Synthetic Separation**: แยกข้อมูลจริงจากการใช้งานออกจากข้อมูลสังเคราะห์อย่างชัดเจน และบันทึกไว้ในฟิลด์ `is_synthetic`
6. **Honest Reporting**: หากข้อมูลจริงยังไม่เพียงพอ ให้รายงานข้อจำกัดของ Dataset และเทียบกับ Baseline อย่างตรงไปตรงมา
7. **Evidence-Based Claims**: ไม่อ้างว่าคำแนะนำของ AI ลดเวลาทำงานได้จริง หากไม่มีการออกแบบทดลองเปรียบเทียบก่อน-หลังรองรับ (ไม่สรุปจากแบบสอบถามความพึงพอใจเพียงอย่างเดียว)
8. **Privacy & Consent**: กำหนดนโยบายความยินยอมและขอบเขตการแยกข้อมูล Workspace ก่อนนำข้อมูลมาฝึกโมเดล

---

## 6. Open Research Decisions (ต้องยืนยันก่อน Training จริง)

- นิยามมาตรฐานของ `Task Type` และ `Complexity`
- นิยามกลุ่มตัวอย่าง/พื้นที่ศึกษา (เช่น ทีมขนาดเล็ก กลุ่มนักศึกษา หรือผู้ใช้รายบุคคล)
- การยืนยัน Target หลัก (ข้อเสนอปัจจุบันคือ `Lead Time` เทียบกับ `Effort Time`)
- นิยามเป็นทางการของ `Delay Label` (เช่น เสร็จหลัง `due_date` หรือเกินเวลาที่ประเมิน)
- นโยบายความยินยอมและความเป็นส่วนตัวของ Dataset ข้าม Workspace
