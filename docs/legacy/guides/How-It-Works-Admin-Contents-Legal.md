> **[LEGACY REFERENCE — Draftly v1]**  
> เอกสารนี้อ้างอิงซอร์สโค้ดระบบเดิม (**Draftly v1** ในโฟลเดอร์ `master/`) ซึ่งยุติการพัฒนาต่อแล้ว โครงการปัจจุบันเปลี่ยนทิศทางสู่ **AI-Powered Project Management System** (React + Vite + TypeScript / Python + FastAPI / PostgreSQL / scikit-learn)  
> เอกสารปัจจุบัน: [PROJECT-BLUEPRINT.md](../../PROJECT-BLUEPRINT.md) | [system-architecture.md](../../system-architecture.md) | [api-contract.md](../../api-contract.md) | [database-erd.md](../../database-erd.md) | [SHARED-CONTRACT-AND-HANDOFF.md](../../team/SHARED-CONTRACT-AND-HANDOFF.md)

# How It Works: Admin Contents (Legacy Archive)

เอกสารนี้อธิบายแนวคิดการทำงานของหน้า `contents/page.jsx` ในระบบ Draftly v1 (หมายเหตุ: โมดูล Legal และ `legalarticles` ถูกลบออกจากระบบถาวรแล้ว)

## 1. การจัดการรูปแบบสีของสถานะ (Dynamic Status Colors)
ในไฟล์หน้า Contents มีการสร้างฟังก์ชัน `getStatusColor` เพื่อเปลี่ยนสีป้าย (Badge) อัตโนมัติ โดยอ้างอิงจากระบบ Workflow ที่เราออกแบบไว้ในสเปค:
```tsx
const getStatusColor = (status) => {
  switch(status) {
    case 'PUBLISHED': return 'bg-green-100 text-green-700'; // เผยแพร่แล้ว = สีเขียว
    case 'REVIEW': return 'bg-orange-100 text-orange-700'; // รอตรวจสอบ = สีส้ม
    case 'PRODUCTION': return 'bg-blue-100 text-blue-700'; // กำลังผลิต = สีน้ำเงิน
    case 'PLANNING': return 'bg-slate-100 text-slate-700'; // วางแผน = สีเทา
  }
};
```
เทคนิคนี้ช่วยให้ผู้ดูแลระบบ (Admin/Manager) มองปราดเดียวก็รู้ทันทีว่างานไหนติดขัดหรือเสร็จสิ้นแล้ว

## 2. โครงสร้างที่นำไปใช้ซ้ำ (Reusable UI Patterns)
หน้าตารางหลักใน Admin Web ใช้โครงสร้างร่วมกัน:
1. **Header**: มีชื่อหน้าและปุ่มเพิ่มรายการมุมขวาบน
2. **Search Bar**: กล่องค้นหาที่มีไอคอนแว่นขยาย (`<Search />`)
3. **Table**: ตารางที่มีส่วนหัว (`<thead>`) และเนื้อหา (`<tbody>`) ที่วนลูปแสดงผล

*(หมายเหตุ: ส่วน Legal Database และ Checklist กฎหมายเดิมถูกลบออกจากระบบถาวรแล้ว)*

