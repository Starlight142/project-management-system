# AI-Powered Project Management System — AI Skills & Rules Package (README-SKILLS.md)

ชุดแพ็กเกจทักษะ (Skills) และกฎ (Rules) แบบพกพาสำหรับติดตั้งและใช้งานร่วมกับ AI Coding Assistant บนเครื่องพัฒนาของ **Developer 1** และ **Developer 2**

---

## 1. ทักษะและกฎที่บรรจุอยู่ในแพ็กเกจ (Workspace Skills & Rules)

| ทักษะ / กฎ | ที่อยู่ไฟล์ | หน้าที่และพฤติกรรม |
| :--- | :--- | :--- |
| **`auto-skills.md` (Rule)** | `rules/auto-skills.md` | กฎบังคับให้ AI หยิบใช้ทักษะที่ติดตั้งอยู่ทั้งระดับ Workspace และ Global อัตโนมัติตามประเภทงาน โดยไม่ต้องรอผู้ใช้พิมพ์คำสั่ง |
| **`ponytail.md` (Rule)** | `rules/ponytail.md` | กฎระเบียบข้อบังคับระดับ Workspace สำหรับการพัฒนาโค้ดแบบ Minimalist Engineering (YAGNI, Reuse, Built-in First) |
| **`ponytail`** | `skills/ponytail/SKILL.md` | ควบคุม AI ให้เขียนโค้ดสั้น กระชับ นำโค้ดเดิมมาใช้ซ้ำ ไม่ลง Library ฟุ่มเฟือย |
| **`diagram-design`** | `skills/diagram-design/SKILL.md` | ออกแบบและสร้างแผนภาพสถาปัตยกรรม/โฟลว์ระบบในรูปแบบ HTML + Inline SVG ระดับ Editorial |
| **`draftly-portable`** | `skills/draftly-portable/SKILL.md` | ทักษะสำหรับย้ายเครื่องและตั้งค่าระบบ **AI-Powered Project Management System** (PostgreSQL/FastAPI/React+Vite) พร้อมส่วนอ้างอิง Legacy `master/` |

---

## 2. ทักษะ Global ที่เรียกใช้ร่วมกันอัตโนมัติ (ตาม `auto-skills.md`)

- **พัฒนาฟีเจอร์ / แก้บั๊ก / Refactor / Migration**: `lean-build`, `investigate-first`, `surgical-patch`, `safe-refactor`, `migration`
- **ออกแบบและสร้าง UI (React + Vite + Tailwind + shadcn/ui)**: `ui-styling`, `design-system`, `ui-ux-pro-max`, `ui-unslop`, `design-taste-frontend`
- **รีวิว / ตรวจคุณภาพ / Commit / เอกสาร / สไลด์**: `ponytail-review`, `ponytail-audit`, `caveman-review`, `verify-and-stop`, `caveman-commit`, `humanizer`, `slides`, `task-observer`, `hf-cli`

---

## 3. วิธีติดตั้งบนเครื่องใหม่ (New Machine Setup)

### ตัวเลือกที่ 1: ผ่านไฟล์ Batch (.bat)
1. เปิดโฟลเดอร์ `tools/ai-skills/`
2. ดับเบิลคลิกไฟล์ `install-skills-to-machine.bat`

### ตัวเลือกที่ 2: ผ่าน PowerShell (.ps1)
เปิด PowerShell ในโฟลเดอร์รากแล้วรัน:
```powershell
powershell -ExecutionPolicy Bypass -File .\tools\ai-skills\install-skills-to-machine.ps1
```
*(หมายเหตุ: ตรวจสอบให้แน่ใจว่าโฟลเดอร์ `.agents/rules/` มีทั้ง `ponytail.md` และ `auto-skills.md`)*

---

## 4. วิธีนำไปใช้กับ AI อื่นๆ (Cross-AI & Role-Specific Prompts)

- **Google Antigravity**: โหลด `.agents/rules/auto-skills.md` และ `.agents/skills/*` อัตโนมัติ
- **Dev 1 / Dev 2 Prompt**: คัดลอก Prompt เฉพาะบทบาทจาก [DEV-1-PLATFORM-SAAS.md](../../docs/team/DEV-1-PLATFORM-SAAS.md) หรือ [DEV-2-PROJECT-AI.md](../../docs/team/DEV-2-PROJECT-AI.md)
- **Universal Session Prompt**: คัดลอกเนื้อหาจาก [AI-PORTABLE-PROMPT.md](../../AI-PORTABLE-PROMPT.md)
