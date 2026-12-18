# Phase 4: AI Intelligence & Research Evaluation

> แผนการดำเนินงาน Phase 4 (ก.ค. – ส.ค. 2027 ตามสมมติฐาน) ครอบคลุม **Milestone M7** และต่อยอดสู่ **Phase 5 (Testing & Final Delivery — M8)**  
> อ้างอิง [ai-research-methodology.md](../ai-research-methodology.md) และ [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.4, 10, 11

---

## 1. Deliverables แยกตามผู้พัฒนา

### Developer 1 — AI Visualization & Data Quality Support
- พัฒนาหรือช่วยปรับแต่ง AI Analytics Visualization บนหน้า Web (`Recharts`)
- ช่วยตรวจสอบความสมบูรณ์และความถูกต้องของข้อมูล (Data Quality) ที่เชื่อมจากโมดูล Workspace/Member

### Developer 2 — ML Training, Evaluation & Prediction API
- **AI 1: Task Time Estimation**: ทดลอง Linear Regression, Random Forest Regressor, Gradient Boosting Regressor เทียบกับ Baseline (รายงาน `MAE`, `RMSE`, `R2`)
- **AI 2: Delay Risk Prediction**: ทดลอง Logistic Regression, Random Forest Classifier เทียบกับ Baseline (รายงาน `Precision`, `Recall`, `F1`, `ROC-AUC`/`PR-AUC`)
- **AI 3: Workflow Recommendation**: ระบบวิเคราะห์คอขวดและเสนอคำแนะนำจากข้อมูลจริงในระบบ
- เปิดใช้งาน API `/api/v1/ai/estimate`, `/api/v1/ai/delay-risk`, `/api/v1/ai/recommendations` ผ่าน FastAPI Backend

---

## 2. Anti-Data-Leakage & Research Gates

1. ใช้เฉพาะ Feature ที่ทราบ ณ เวลาทำนาย (`T_predict`) ห้ามใช้ข้อมูลหลังจบงาน
2. แบ่ง Train / Validation / Test ตามลำดับเวลา (`chronological split`)
3. แยกข้อมูลจริงและข้อมูลสังเคราะห์ชัดเจน รายงานข้อจำกัดของ Dataset อย่างตรงไปตรงมา
4. ปฏิบัติตามนโยบายความยินยอมและแยกข้อมูลข้าม Workspace ก่อนนำข้อมูลมาฝึกโมเดล
5. เตรียมเข้าสู่ **Phase 5 (ก.ย. – ต.ค. 2027 | M8)**: User Testing, Permission/Billing Testing, AI Evaluation Report และ Final Demo
