# 5. Task Deliverables, External Links & Attachment Storage Strategy

> ปรับปรุงจากเอกสารเดิม (`Cloud Object Storage Pipeline`) ให้ตรงกับขอบเขต **Task Deliverables & Attachments** ใน [PROJECT-BLUEPRINT.md](../PROJECT-BLUEPRINT.md) Section 2.1, 2.3, 2.7 และ 16

---

## 1. ขอบเขตตามลำดับความสำคัญ (MVP vs Should Have)

- **MVP (Must Have)**: รองรับการแนบลิงก์ส่งมอบงาน (External Links เช่น Google Drive, GitHub PR, Figma, Docs) และคำอธิบายประกอบใน `task_attachments` และ `task_reviews`
- **Should Have (ทำเฉพาะเมื่อ Core และพื้นที่จัดเก็บพร้อม)**: รองรับ File Attachment Upload พร้อมกำหนดขอบเขตขนาดไฟล์ ประเภทไฟล์ที่อนุญาต และตรวจสอบโควตา Storage Usage ต่อ Workspace

---

## 2. การป้องกันความปลอดภัยและข้อจำกัดไฟล์ (Security & Limits)

1. **Workspace & Project Access Check**: ดาวน์โหลดหรือเข้าถึง Metadata ไฟล์ได้เฉพาะสมาชิกที่มีสิทธิ์ใน Workspace/Project นั้น ผ่าน FastAPI Backend เท่านั้น
2. **Allowlist & Size Limit**: กำหนดรายการ MIME types ที่อนุญาต (เช่น PDF, PNG, JPG, DOCX, ZIP) และขนาดไฟล์สูงสุดต่อไฟล์ (รอสรุปตัวเลขและ Storage backend ใน Open Decisions)
3. **Storage Quota Integration**: เชื่อมต่อ `usage_records.storage_bytes` เพื่อบังคับขีดจำกัดตามแพ็กเกจใน `plan_entitlements`
4. **Open Decision**: เลือกใช้ Local Storage สำหรับการทดสอบในโครงงาน หรือ Object Storage (เช่น S3-compatible / MinIO) ตามความพร้อมของสภาพแวดล้อม Deploy
