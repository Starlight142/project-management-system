# AI-Powered Project Management System

> **Project Blueprint สำหรับโครงงานปริญญาตรีที่พัฒนาโดย Developer 2 คน**  
> รูปแบบผลิตภัณฑ์: Jira-inspired Web Application พร้อม Mobile Application ในระยะถัดไป  
> สถานะเอกสาร: Working Draft — ใช้เป็นเอกสารกลางสำหรับวางโครงใน VS Code และ GitHub

---

## 1. ภาพรวมโครงการ

### 1.1 แนวคิดของระบบ

พัฒนา Web Application สำหรับบริหารจัดการโปรเจกต์และงานอเนกประสงค์ (General-Purpose Project Management System) ผู้ใช้สามารถสร้างโปรเจกต์ได้หลากหลายประเภท ไม่จำกัดเฉพาะงาน Content สื่อ หรืออุตสาหกรรมใดอุตสาหกรรมหนึ่ง

ระบบได้รับแรงบันดาลใจด้านรูปแบบการทำงานจาก Jira เช่น Project, Issue/Task, Workflow, Board, List, Timeline, Activity และการกำหนดสิทธิ์ แต่ต้องออกแบบชื่อ หน้าตา และประสบการณ์ใช้งานให้เป็นเอกลักษณ์ของผลิตภัณฑ์ตนเอง ไม่คัดลอกหน้าจอหรือองค์ประกอบเฉพาะของ Jira

### 1.2 เป้าหมาย

1. ให้ผู้ใช้สร้างและจัดการ Workspace, Project, Task และ Sub-task ได้
2. รองรับการทำงานคนเดียว (Solo) และการทำงานร่วมกันเป็นทีม (Team)
3. ติดตามสถานะ ความคืบหน้า ผู้รับผิดชอบ และเวลาที่ใช้จริงได้
4. มีระบบสมาชิก บทบาท และสิทธิ์การเข้าถึง
5. มีระบบ Subscription และจำกัดการใช้งานตามแพ็กเกจ
6. ใช้ Machine Learning วิเคราะห์ระยะเวลางานและความเสี่ยงของความล่าช้า
7. ประเมินระบบและโมเดลด้วยการทดลองที่มีหลักฐานรองรับ

### 1.3 ข้อกำหนดที่ยืนยันแล้ว

- เป็นโครงงานระดับปริญญาตรี
- มีผู้พัฒนา 2 คน
- กำหนดส่งภายในเดือนตุลาคม **(ปี 2027 เป็นสมมติฐานตามแผนงานปัจจุบัน ต้องยืนยันกับกำหนดส่งจริงของสถาบัน)**
- รูปแบบหลักเป็น Web Application
- หน้าจอบนคอมพิวเตอร์ให้มีแนวทางการใช้งานคล้ายเครื่องมือ Project Management เช่น Jira
- ไม่พัฒนา Desktop Application
- รองรับการใช้งานผ่าน Mobile Browser ด้วย Responsive Design
- วางแผนทำ Mobile Application ด้วย React Native + Expo ภายหลัง Web Application เสร็จ
- แพ็กเกจมีรอบชำระเงินทั้งรายเดือนและรายปี
- สมาชิกเพิ่มเติมซื้อเป็น Add-on ได้ในแพ็กเกจที่รองรับ
- มี Free Trial ระยะเวลา 14 วัน
- AI เป็นส่วนสำคัญของโครงงาน โดยเน้น Machine Learning และการประเมินผล

---

## 2. ขอบเขตระบบ (Project Scope)

แบ่งระบบเป็น 3 กลุ่มเพื่อควบคุมขอบเขตให้เหมาะกับผู้พัฒนา 2 คน

### 2.1 Core Project Management — ต้องพัฒนา

| Module | ขอบเขต |
|---|---|
| Authentication | สมัครสมาชิก เข้าสู่ระบบ ออกจากระบบ และจัดการบัญชี |
| Workspace | สร้างและจัดการพื้นที่ทำงาน |
| Workspace Members & Invitation | เชิญสมาชิกด้วย Invite Link หรือ Invite Code และจัดการสถานะคำเชิญ (Email Invite เป็นทางเลือก) |
| Role & Permission | แยกสิทธิ์ระดับ Platform, Workspace และ Project |
| Project Management | สร้าง แก้ไข Archive และจัดการโปรเจกต์ |
| Task Management | สร้าง แก้ไข มอบหมาย และติดตาม Task / Sub-task |
| Workflow | กำหนดสถานะและลำดับการทำงาน |
| Board | Kanban Board พร้อม Drag & Drop |
| List | แสดงงานเป็นตาราง พร้อมค้นหา กรอง และเรียงลำดับ |
| Task Review & Approval | ส่งงานตรวจสอบ แสดงความคิดเห็น ส่งกลับแก้ไข และอนุมัติ |
| Work Updates & Comments | อัปเดตความคืบหน้าและสื่อสารภายใน Task |
| Notifications | แจ้งเตือนเหตุการณ์สำคัญภายในระบบ (In-App Notification) |
| Task Deliverables | แนบลิงก์หรือข้อมูลส่งมอบประกอบงาน (File Upload เป็น Should Have) |
| Activity Log | เก็บประวัติการเปลี่ยนแปลงงานและโปรเจกต์ |
| Time Tracking | บันทึกเวลาที่ใช้จริงและระยะเวลาของงาน |
| Milestones & Schedule | กำหนดเป้าหมายสำคัญและกำหนดส่งระดับโปรเจกต์ (Should Have) |
| Descriptive Analytics | สรุปข้อมูลเวลา ความคืบหน้า งานล่าช้า และรูปแบบการทำงาน |
| Dashboard | แสดงภาพรวมโปรเจกต์ งานค้าง งานล่าช้า และความคืบหน้า |

### 2.2 SaaS / Subscription — ต้องมีในระดับโครงงาน

- Free, Plus และ Team Plans
- เลือกรอบชำระเงินรายเดือนหรือรายปี
- ทดลองใช้ Team 14 วันตามแนวทางที่เสนอ
- ตรวจสอบจำนวน Active Projects
- ตรวจสอบจำนวนสมาชิก/Seats
- ซื้อ Additional Member ในแพ็กเกจที่รองรับ
- Upgrade / Downgrade
- Subscription Status และวันหมดอายุ
- Payment History และ Payment Simulation หรือ Sandbox
- ไม่จำเป็นต้องเชื่อมต่อ Payment Gateway จริงในระยะแรก

### 2.3 Collaboration, Review & Productivity — ฟังก์ชันที่นำแนวคิดจาก Proposal เดิมมาปรับใช้

แนวคิดจาก Proposal เดิมที่ยังมีประโยชน์ ได้แก่ การมอบหมายงาน การตรวจสอบงาน การส่งกลับไปแก้ไข การแจ้งเตือน การเก็บประวัติ และการวิเคราะห์ระยะเวลาระดับบุคคล/ทีม โดยปรับจากกระบวนการผลิต Content ให้เป็นกระบวนการทำงานทั่วไป

**Review & Approval Workflow**
- Task สามารถส่งเข้าสู่การตรวจสอบได้
- กำหนด Reviewer ได้ตามสิทธิ์
- Reviewer แสดงความคิดเห็นและส่งงานกลับไปแก้ไขได้
- บันทึกผลการตรวจสอบ ผู้ตรวจสอบ และเวลา
- การอนุมัติไม่ควรเท่ากับการเปลี่ยนสถานะเป็น Done โดยอัตโนมัติ เว้นแต่ Workflow ของโปรเจกต์กำหนดไว้

**Notification**
- แจ้งเตือนเมื่อได้รับมอบหมาย Task
- แจ้งเตือนเมื่อมีการ Mention
- แจ้งเตือนเมื่อ Task ถูกส่งตรวจสอบหรือส่งกลับแก้ไข
- แจ้งเตือนเมื่อสถานะหรือกำหนดส่งเปลี่ยน
- แจ้งเตือนเมื่อ Task ใกล้ครบกำหนดหรือเลยกำหนด
- ระยะแรกให้ทำ In-App Notification ก่อน ส่วน Email/Push เป็นส่วนต่อยอด

**Invitations**
- เชิญสมาชิกด้วย Invite Link หรือ Invite Code เป็นความสามารถหลัก
- Email Invitation เป็นทางเลือก หากมีเวลาพัฒนาและบริการส่งอีเมลพร้อม
- คำเชิญต้องมีสถานะ เช่น Pending, Accepted, Expired และ Revoked
- ต้องตรวจสอบสิทธิ์และ Seat Limit ก่อนเปิดใช้งานสมาชิก

**Templates, Deliverables & Schedule**
- รองรับ Project Template และ Workflow Template เป็นฟังก์ชันลำดับรอง
- รองรับ Milestone และกำหนดส่งระดับ Project
- พิจารณาไฟล์แนบและลิงก์ประกอบ Task โดยกำหนดขนาดและประเภทไฟล์ให้ชัดเจน

**Solo / Team Workspace**
- Solo Workspace คือพื้นที่ทำงานของผู้ใช้คนเดียว
- Team Workspace คือพื้นที่ทำงานร่วมกันหลายคน
- ทั้งสองรูปแบบใช้ Project, Task, Workflow และ Time Tracking Model ชุดเดียวกัน ไม่แยกระบบเป็นคนละชุด

### 2.4 AI Intelligence — จุดเด่นเชิงวิจัย

**AI 1: Task Time Estimation**
- ประเมิน Lead Time ที่งานน่าจะใช้
- เปรียบเทียบเวลาที่ผู้ใช้ประเมินกับค่าที่โมเดลทำนาย
- เปรียบเทียบค่าทำนายกับเวลาที่เกิดขึ้นจริง

**AI 2: Delay Risk Prediction**
- จำแนกความเสี่ยงที่งานจะล่าช้า
- แสดงระดับความเสี่ยงและปัจจัยที่เกี่ยวข้อง
- ต้องใช้เฉพาะข้อมูลที่ทราบ ณ เวลาที่ทำการทำนาย เพื่อป้องกัน Data Leakage

**AI 3: Workflow Recommendation**
- วิเคราะห์ขั้นตอนที่ใช้เวลานานหรือเป็นคอขวด
- เสนอแนวทางปรับปรุงลำดับหรือกระบวนการทำงาน
- อธิบายเหตุผลโดยอ้างอิงข้อมูลที่ระบบมี
- สามารถเริ่มจากกฎและผลการวิเคราะห์ ไม่จำเป็นต้องฝึกโมเดลแยก

### 2.5 สิ่งที่ยังไม่อยู่ในขอบเขตหลัก

- Desktop Application
- Marketplace สำหรับซื้อขาย Template
- Enterprise Integration ขนาดใหญ่
- Payment Gateway สำหรับรับเงินจริงใน Production
- AI Chatbot ทั่วไปที่ไม่เกี่ยวกับโจทย์วิจัย
- Fine-tuning LLM เอง
- Advanced Automation Builder
- Automatic Task Assignment
- ระบบ AI ที่นำข้อมูลข้าม Workspace มา Train รวมกันโดยไม่มีนโยบายและความยินยอมที่เหมาะสม

### 2.6 กลุ่มผู้ใช้งานและ Role Model

ปรับบทบาทจาก Proposal เดิม (Freelancer, Manager, Member, Admin) ให้เหมาะกับระบบอเนกประสงค์ โดยแยกบทบาทตามขอบเขตการควบคุมดังนี้

| Role | Scope | หน้าที่หลัก |
|---|---|---|
| Platform Admin | ทั้งระบบ | ดูแลบัญชีผู้ใช้ Workspace แพ็กเกจ และข้อมูลระบบ |
| Workspace Owner | Workspace | เป็นเจ้าของพื้นที่ทำงาน จัดการ Subscription และกำหนดผู้ดูแล |
| Workspace Admin | Workspace | จัดการสมาชิก การตั้งค่า และสิทธิ์ภายใน Workspace ตามที่ Owner อนุญาต |
| Project Manager | Project | จัดการโปรเจกต์ Workflow มอบหมายงาน และตรวจสอบงาน |
| Member | Workspace/Project | ทำงานตาม Task ที่ได้รับมอบหมายและอัปเดตความคืบหน้า |
| Viewer | Workspace/Project | ดูข้อมูลที่ได้รับอนุญาตโดยไม่แก้ไขข้อมูล |

ข้อกำหนด:
- Solo และ Team เป็นประเภท Workspace ไม่ใช่ Role
- คนหนึ่งอาจเป็น Owner ใน Workspace หนึ่ง และเป็น Member ในอีก Workspace ได้
- Project Manager เป็นสิทธิ์ระดับโปรเจกต์ ไม่ควรให้สิทธิ์ Admin ของ Workspace โดยอัตโนมัติ
- Platform Admin ต้องแยกจาก Workspace Admin
- การตรวจสิทธิ์ต้องทำที่ Backend ทุกครั้ง ไม่พึ่งการซ่อนปุ่มใน Frontend

### 2.7 ลำดับความสำคัญของฟังก์ชันสำหรับทีม 2 คน

| Priority | ฟังก์ชัน | แนวทาง |
|---|---|---|
| Must Have | Authentication, Workspace, Project, Task, Role/Permission | ต้องเสร็จ |
| Must Have | Kanban, Workflow, Activity Log, Time Tracking | ต้องเสร็จ |
| Must Have | Review & Approval ขั้นพื้นฐาน | ต้องเสร็จ |
| Must Have | In-App Notification | ต้องเสร็จในขอบเขตพื้นฐาน |
| Must Have | Invitation Link หรือ Invite Code | ทำอย่างน้อยหนึ่งวิธี; Email Invite เป็นทางเลือก |
| Must Have | Descriptive Analytics | ต้องมีค่าพื้นฐานก่อน AI |
| Must Have | Subscription / Trial / Package Limit แบบ Simulation | ต้องมี Logic ที่ทดสอบได้ |
| Research Highlight | AI Time Estimation และ Delay Risk Prediction | ต้องทดลองและประเมินผล |
| Should Have | Project / Workflow Template | ทำเมื่อ Core เสถียร |
| Should Have | Milestone และ Timeline | ทำเมื่อมีเวลา |
| Should Have | File Attachment Upload | ทำเฉพาะเมื่อการจัดเก็บไฟล์พร้อม; MVP รองรับลิงก์ก่อน |
| Future | Email/Push Notification, Marketplace, Advanced Automation | ไม่จำเป็นต่อการส่งมอบรอบแรก |

---

## 3. รูปแบบ Web Application ที่ต้องการ

### 3.1 แนวทางหน้าจอ Desktop

ออกแบบประสบการณ์ใช้งานให้เป็นเครื่องมือ Project Management แบบ Jira-inspired โดยใช้ Layout หลักดังนี้

- **Top Navigation:** Workspace Selector, Search, Create, Notifications และ User Profile
- **Left Sidebar:** Dashboard, Projects, My Work, Calendar, Reports, Members และ Settings
- **Main Content:** แสดงเนื้อหาตามเมนู เช่น Project Overview, Board, List หรือ Reports

### 3.2 เมนูหลัก

| เมนู | หน้าที่ |
|---|---|
| Dashboard | ภาพรวมงานและโปรเจกต์ |
| Projects | รายการโปรเจกต์ทั้งหมด |
| My Work | งานที่ผู้ใช้ได้รับมอบหมาย |
| Board | Kanban Board ของโปรเจกต์ |
| List | ตารางรายการ Task |
| Timeline | แผนและช่วงเวลาการทำงาน (ถ้าอยู่ในขอบเขตเวลา) |
| Calendar | กำหนดส่งและตารางงาน (ถ้าอยู่ในขอบเขตเวลา) |
| Reports | สถิติและรายงาน |
| Notifications | การแจ้งเตือนและรายการกิจกรรมที่เกี่ยวข้อง |
| Approvals | งานที่รอตรวจสอบหรืออนุมัติ (อาจรวมอยู่ใน My Work ได้) |
| Members | สมาชิกและสิทธิ์ |
| Settings | ตั้งค่า Workspace และบัญชี |
| Billing | แพ็กเกจและการชำระเงิน |

### 3.3 หน้า Project

ภายในโปรเจกต์หนึ่งควรมีมุมมองที่ใช้ข้อมูลชุดเดียวกัน ได้แก่:

- Overview
- Board
- List
- Timeline (Optional)
- Calendar (Optional)
- Reports
- Settings

### 3.4 Task / Issue Card

ข้อมูลบนการ์ดงานควรมีอย่างน้อย:

- Task Key เช่น `PROJ-001`
- ชื่องาน
- Status
- Priority
- Assignee
- Due Date
- ประเภท Task

เมื่อเปิด Task Detail ให้แสดงรายละเอียด คำอธิบาย Sub-task, Dependency, Comments, Review/Approval History, Attachments/Links, Activity History และ Time Logs ตามสิทธิ์ของผู้ใช้

### 3.5 Mobile Strategy

- ระยะแรก: Responsive Web รองรับหน้าจอมือถือ
- ระยะถัดไป: React Native + Expo สำหรับ Android และ iOS
- Mobile App ใช้ Backend API, Authentication และ Database ชุดเดียวกับ Web
- Mobile เน้นดูโปรเจกต์ อัปเดต Task เปลี่ยนสถานะ แสดงความคิดเห็น บันทึกเวลา และรับ Notification
- ไม่จำเป็นต้องนำ Admin Dashboard หรือความสามารถทุกอย่างของ Desktop ไปใส่ใน Mobile

---

## 4. Technology Stack

### 4.1 Web Frontend

| เทคโนโลยี | หน้าที่ |
|---|---|
| React | พัฒนา UI แบบ Component |
| Vite | Development Server และ Build Tool |
| TypeScript | Type Safety |
| Tailwind CSS | Styling และ Responsive Layout |
| shadcn/ui | ชุด UI Components ที่นำมาปรับแต่งได้ |
| React Router | Routing |
| TanStack Query | จัดการ Server State และ API Requests |
| TanStack Table | ตาราง Task และข้อมูล |
| dnd-kit | Drag & Drop Kanban |
| Recharts | กราฟ Dashboard และ AI Analytics |

### 4.2 Backend

| เทคโนโลยี | หน้าที่ |
|---|---|
| Python | ภาษาหลักฝั่ง Backend และ AI |
| FastAPI | REST API |
| Pydantic | Validation ของ Request / Response |
| SQLAlchemy | ORM |
| Alembic | Database Migration |
| JWT หรือ Session-based Auth | Authentication (เลือกแนวทางเดียวและออกแบบให้ปลอดภัย) |

### 4.3 Database และ AI

| เทคโนโลยี | หน้าที่ |
|---|---|
| PostgreSQL | Relational Database (รันแบบ Native บนเครื่องเป็นหลัก หรือผ่าน Docker Compose เป็นทางเลือก) |
| pandas | Data Preparation |
| NumPy | Numerical Processing |
| scikit-learn | Machine Learning |
| matplotlib | Visualization สำหรับการทดลอง |
| joblib | บันทึก/โหลดโมเดลที่ฝึกแล้ว |

### 4.4 Mobile ในอนาคต

- React Native
- Expo
- TypeScript
- ใช้ FastAPI Backend ชุดเดิม

### 4.5 เครื่องมือทีมพัฒนา

- Visual Studio Code
- Git และ GitHub
- Postman หรือ Bruno สำหรับทดสอบ API
- Figma สำหรับ UI/UX
- PostgreSQL (ติดตั้งและรันแบบ Native บนเครื่อง + pgAdmin เป็นแนวทางหลัก) และ Docker Compose (ทางเลือกสำหรับผู้ที่สะดวกใช้ Container)

> หมายเหตุ: เทคโนโลยีเป็นข้อเสนอของโครงการ ควรตรวจสอบ Version และ Compatibility ตอนเริ่มติดตั้งจริง และบันทึก Version ที่ใช้ไว้ใน `package-lock.json` / `requirements.txt` หรือไฟล์ Lock ที่เหมาะสม

---

## 5. System Architecture

ใช้แนวทาง **Modular Monolith** เพื่อลดความซับซ้อนในการพัฒนาและ Deploy สำหรับทีม 2 คน

```text
                 +--------------------------+
                 |       Web Frontend       |
                 | React + Vite + TypeScript|
                 +------------+-------------+
                              |
                              | REST API
                              v
                 +--------------------------+
                 |       FastAPI Backend    |
                 |                          |
                 | Auth / Workspace         |
                 | Project / Task           |
                 | Workflow / Tracking      |
                 | Subscription / Billing   |
                 | AI Integration           |
                 +------+-------------+-----+
                        |             |
                        v             v
              +----------------+  +------------------+
              |  PostgreSQL    |  | ML Model Module  |
              | Application DB |  | scikit-learn     |
              +----------------+  +------------------+

       Future:
       +--------------------------+
       | Mobile App               |
       | React Native + Expo      |
       +------------+-------------+
                    |
                    +---- ใช้ REST API ชุดเดิม
```

หลักการ:

1. Web และ Mobile ใช้ Backend API ชุดเดียวกัน
2. AI ถูกเรียกผ่าน Backend ไม่ให้ Frontend เข้าถึงไฟล์โมเดลโดยตรง
3. ทุกข้อมูลที่เป็นของ Workspace ต้องมีขอบเขตการเข้าถึงชัดเจน
4. Backend ต้องตรวจสอบ Authentication, Permission และ Subscription Limit ทุกครั้งที่ทำรายการสำคัญ
5. เริ่มจาก Modular Monolith ไม่จำเป็นต้องใช้ Microservices

---

## 6. Folder Structure สำหรับ VS Code

```text
project-management-system/
│
├── frontend/                          # Web Application
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── ui/
│   │   │   ├── layout/
│   │   │   └── shared/
│   │   ├── features/
│   │   │   ├── auth/                   # Dev 1
│   │   │   ├── workspace/              # Dev 1
│   │   │   ├── members/                # Dev 1
│   │   │   ├── permissions/            # Dev 1
│   │   │   ├── subscription/           # Dev 1
│   │   │   ├── notifications/          # Dev 2; shared event contract
│   │   │   ├── invitations/            # Dev 1
│   │   │   ├── projects/               # Dev 2
│   │   │   ├── tasks/                  # Dev 2
│   │   │   ├── kanban/                 # Dev 2
│   │   │   ├── workflow/               # Dev 2
│   │   │   ├── review/                 # Dev 2
│   │   │   ├── template/               # Optional / later
│   │   │   ├── tracking/               # Dev 2
│   │   │   └── ai/                     # Dev 2
│   │   ├── pages/
│   │   ├── routes/
│   │   ├── services/                   # API client และ shared requests
│   │   ├── hooks/
│   │   ├── types/                      # Shared frontend types
│   │   ├── utils/
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
│
├── backend/                            # FastAPI Backend
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── router.py
│   │   │       └── endpoints/
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── permissions.py
│   │   ├── database/
│   │   │   ├── session.py
│   │   │   └── base.py
│   │   ├── models/                     # SQLAlchemy models
│   │   ├── schemas/                    # Pydantic schemas
│   │   ├── modules/
│   │   │   ├── auth/                   # Dev 1
│   │   │   ├── workspace/              # Dev 1
│   │   │   ├── member/                 # Dev 1
│   │   │   ├── permission/             # Dev 1
│   │   │   ├── subscription/           # Dev 1
│   │   │   ├── invitation/             # Dev 1
│   │   │   ├── notification/           # Dev 2; shared event contract
│   │   │   ├── project/                # Dev 2
│   │   │   ├── task/                   # Dev 2
│   │   │   ├── workflow/               # Dev 2
│   │   │   ├── review/                 # Dev 2
│   │   │   ├── template/               # Optional / later
│   │   │   ├── tracking/               # Dev 2
│   │   │   └── ai/                     # Dev 2
│   │   │       ├── dataset/
│   │   │       ├── preprocessing/
│   │   │       ├── training/
│   │   │       ├── evaluation/
│   │   │       ├── prediction/
│   │   │       └── saved_models/
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   └── requirements.txt
│
├── mobile/                             # Future phase; do not build initially
│   └── README.md
│
├── database/
│   └── seed/
│
├── docs/
│   ├── requirements.md
│   ├── system-architecture.md
│   ├── database-erd.md
│   ├── api-contract.md
│   ├── ai-research-methodology.md
│   ├── data-dictionary.md
│   ├── testing-plan.md
│   └── roadmap.md
│
├── .env.example
├── .gitignore
├── docker-compose.yml                # Optional: ทางเลือกสำหรับรัน PostgreSQL ผ่าน Docker
└── README.md
```

> ไม่ต้องสร้างทุก Folder และไฟล์ตั้งแต่วันแรก ให้สร้างเฉพาะโครงสร้างพื้นฐานก่อน แล้วเพิ่มตาม Module ที่เริ่มพัฒนา

---

## 7. การแบ่งงาน Developer 2 คน

ใช้แนวทาง **Feature-Based Ownership**: แต่ละคนรับผิดชอบทั้ง Frontend และ Backend ของชุด Module ที่ตนดูแล ไม่แบ่งแบบคนหนึ่งทำเฉพาะ Frontend และอีกคนทำเฉพาะ Backend

### 7.1 Developer 1 — Platform & SaaS

**Frontend**
- Login / Register
- User Profile
- Workspace Selector และ Workspace Settings
- Member Management UI
- Role & Permission UI
- Subscription / Billing UI
- Admin และ Package Management UI

**Backend**
- Authentication API
- User Management
- Workspace API
- Workspace Member API
- Invitation API (Invite Link/Code และสถานะคำเชิญ)
- Role & Permission Logic
- Subscription Logic
- Package / Entitlement Checks
- Trial Management
- Additional Member / Seat Logic
- Payment Simulation และ Payment History

**เอกสาร/การทดสอบที่รับผิดชอบ**
- Auth และ Workspace API Documentation
- Subscription Test Cases
- Permission Test Cases
- Invitation Test Cases
- ช่วยตรวจสอบ Data Quality และความถูกต้องของข้อมูลที่ใช้กับ AI
- ส่งเหตุการณ์จาก Invitation / Subscription ไปยัง Notification Service ตาม Contract ที่ตกลงร่วมกัน

### 7.2 Developer 2 — Project Management & AI

**Frontend**
- Project Dashboard
- Project Management UI
- Task / Sub-task UI
- Task Detail Drawer
- Kanban Board และ Drag & Drop
- Workflow UI
- Time Tracking UI
- Reports และ AI Dashboard

**Backend**
- Project API
- Task / Sub-task API
- Task Dependency
- Workflow Logic
- Activity Log
- Comments / Work Updates
- Review & Approval Logic ขั้นพื้นฐาน
- Notification Service และ In-App Notification UI/API
- รับ Event จาก Project, Task, Review และจาก Dev 1 ผ่าน Contract ที่ตกลงร่วมกัน
- Time Tracking
- Reporting / Analytics API
- AI Dataset Pipeline
- ML Training / Evaluation
- AI Prediction API

**เอกสาร/การทดสอบที่รับผิดชอบ**
- Project และ Task API Documentation
- Review / Approval และ Notification Event Documentation
- AI Research Methodology
- Data Dictionary สำหรับ AI
- Model Evaluation Report

### 7.3 งานที่ต้องทำร่วมกัน

- Requirement Analysis และ Scope
- System Architecture
- Database ERD และ Data Ownership
- API Contract ก่อนเริ่มทำ Frontend/Backend คู่ขนาน
- การกำหนด Feature และ Label สำหรับ Machine Learning
- Integration Testing
- Security และ Workspace Isolation Testing
- User Testing / Usability Evaluation
- วิเคราะห์ผลการทดลอง
- รายงานและการนำเสนอ

### 7.4 กติกาการแบ่งไฟล์และลดการชนกัน

1. Dev 1 เป็นเจ้าของ Module `auth`, `workspace`, `member`, `permission`, `invitation`, `subscription`
2. Dev 2 เป็นเจ้าของ Module `project`, `task`, `workflow`, `review`, `tracking`, `notification`, `ai`
3. Dev 1 ส่ง Notification Event จาก Invitation / Subscription ผ่าน Service Contract ที่ Dev 2 กำหนดร่วมกัน
4. `core`, API router หลัก, Database base และไฟล์ตั้งค่ากลางต้องตกลงและแก้ร่วมกันผ่าน Pull Request
5. กำหนดเจ้าของไฟล์ Migration ให้ชัดเจนในแต่ละรอบ และให้ทั้งสองคน Review
6. ห้ามแก้ API Contract หรือ Schema โดยไม่แจ้งผู้ที่ใช้ข้อมูลนั้น
7. ใช้ Feature Branch และ Pull Request แทนการ Push เข้า `main` โดยตรง
8. ทุก Feature ต้องมี Acceptance Criteria และ Test อย่างน้อยระดับที่เหมาะสมก่อน Merge

---

## 8. Database และ Entity ที่ต้องวางแผน

รายการนี้เป็นชุด Entity ระดับแนวคิด ไม่ใช่ Schema ขั้นสุดท้าย

### 8.1 User / Workspace / Permission

- User
- Workspace
- WorkspaceMember
- Role
- Permission
- RolePermission
- Invitation
- Notification
- NotificationPreference (Optional)

### 8.2 Project / Task / Workflow

- Project
- ProjectMember (ถ้าต้องกำหนดสมาชิกแยกตาม Project)
- Task
- TaskDependency
- Workflow
- WorkflowStatus
- TaskStatusHistory
- Comment
- ReviewRequest หรือ TaskReview
- TaskAttachment (ถ้าทำระบบไฟล์แนบ)
- ActivityLog
- TimeLog
- ProjectMilestone (ถ้าทำ Milestone)
- ProjectTemplate / WorkflowTemplate (Optional)

### 8.3 Subscription / Billing

- Plan
- PlanPrice
- PlanEntitlement
- Subscription
- SubscriptionItem
- Trial
- Invoice
- Payment
- UsageRecord

### 8.4 AI / Research

- DatasetRecord หรือข้อมูล Training Dataset ในรูปแบบที่เหมาะสม
- AIPrediction
- AIModelVersion
- ModelEvaluation

### 8.5 หลักการ Database สำคัญ

- ข้อมูลของ Workspace ต้องแยกจากกันและตรวจสอบสิทธิ์ทุกครั้ง
- กำหนด Foreign Key และ Referential Integrity
- ใช้ Migration เพื่อควบคุมการเปลี่ยน Schema
- เก็บเวลาในรูปแบบมาตรฐานและแปลง Time Zone ตอนแสดงผล
- แยก Estimated Duration, Lead Time และ Effort Time ให้ชัดเจน
- เก็บประวัติการเปลี่ยนสถานะเพื่อใช้วิเคราะห์ย้อนหลัง
- ออกแบบ Soft Delete / Archive ตามความเหมาะสม เพื่อไม่ให้ข้อมูลหายโดยไม่ตั้งใจ

---

## 9. Subscription & Pricing

### 9.1 แพ็กเกจเบื้องต้น

| แพ็กเกจ | รายเดือน | รายปี (ข้อเสนอ) | Active Projects | Included Members |
|---|---:|---:|---:|---:|
| Free | ฟรี | ฟรี | 1 | 2 |
| Plus | 100 บาท | 1,000 บาท | 3 | 5 |
| Team | 249 บาท | 2,490 บาท | 10 | 10 |
| Business | กำหนดภายหลัง | กำหนดภายหลัง | กำหนดภายหลัง | กำหนดภายหลัง |

**หมายเหตุ:** ราคา Plus/Team รายเดือน 100/249 บาทเป็นแนวทางที่เสนอไว้ ส่วนราคาต่อปีเป็นข้อเสนอจากการให้ส่วนลดเทียบเท่าจ่าย 10 เดือน ยังต้องยืนยันก่อนถือเป็นราคาสุดท้าย

### 9.2 Additional Member

- แนวทางราคาที่เสนอ: 20 บาท/คน/เดือน หรือ 200 บาท/คน/ปี
- Free ไม่รองรับการซื้อ Seat เพิ่มตามข้อเสนอปัจจุบัน
- Plus และ Team รองรับ Additional Member
- จำนวนสมาชิกสูงสุดหลังซื้อเพิ่มยังต้องยืนยัน
- Owner ถูกนับเป็นหนึ่ง Seat ตามแนวทางที่เสนอ
- ต้องตรวจสอบ Seat ก่อนส่งคำเชิญหรือเปิดใช้งานสมาชิก
- การเพิ่ม Seat ระหว่างรอบบิลควรพิจารณา Proration
- การลด Seat มีผลรอบบิลถัดไปตามนโยบายที่กำหนด

### 9.3 Trial

- แนวทางที่เสนอ: ทดลองใช้ Team 14 วัน
- หนึ่ง Workspace ทดลองได้หนึ่งครั้ง (ต้องยืนยัน)
- แจ้งเตือนก่อนหมด Trial
- เมื่อหมด Trial ให้เปลี่ยนเป็น Free หากไม่มีการสมัครแพ็กเกจแบบชำระเงิน
- ไม่เรียกเก็บเงินอัตโนมัติโดยไม่มีความยินยอม
- หากข้อมูลหรือจำนวนสมาชิก/โปรเจกต์เกิน Free Limit ต้องมี Grace Period และนโยบาย Read-only / Archive ที่ชัดเจน
- ห้ามลบข้อมูลผู้ใช้โดยอัตโนมัติเมื่อ Trial หรือ Subscription หมดอายุ

### 9.4 Usage & Entitlement

สร้างระบบกลางเพื่อตรวจสอบ:

- Active Project Count
- Active Member / Seat Count
- Feature Access
- Storage Usage (ถ้ามีการเก็บไฟล์)
- AI Usage / Credit (อนาคต)

การตรวจสิทธิ์ต้องทำที่ Backend ไม่ใช่แค่ซ่อนปุ่มใน Frontend

---

## 10. AI Research Plan

### 10.1 Research Questions

- **RQ1:** Machine Learning สามารถทำนายระยะเวลาการทำงานของ Task จากคุณลักษณะของงานและข้อมูลในอดีตได้แม่นยำเพียงใด?
- **RQ2:** Machine Learning สามารถจำแนกความเสี่ยงที่ Task จะล่าช้าได้มีประสิทธิภาพเพียงใด?
- **RQ3:** การนำผลวิเคราะห์และคำแนะนำจาก AI มาแสดงในระบบช่วยสนับสนุนการวางแผนและการตัดสินใจของผู้ใช้ได้หรือไม่?

### 10.2 ข้อมูลที่ควรจัดเก็บ

| Feature | คำอธิบาย |
|---|---|
| Task Type | ประเภทงาน |
| Priority | ระดับความสำคัญ |
| Complexity | ความซับซ้อนของงาน |
| Estimated Duration | เวลาที่ผู้ใช้ประเมิน |
| Actual Lead Time | วันปฏิทินตั้งแต่เริ่มถึงเสร็จ |
| Effort Time | ชั่วโมงทำงานจริง |
| Sub-task Count | จำนวนงานย่อย |
| Dependency Count | จำนวนงานที่เกี่ยวข้อง |
| Workload | ภาระงานของผู้รับผิดชอบ ณ เวลาทำนาย |
| Workflow Stage | ขั้นตอนการทำงาน |
| Delay Status | Label ว่างานล่าช้าหรือไม่ ตามนิยามที่กำหนด |

**ข้อสำคัญ:** ต้องแยก `Lead Time` ออกจาก `Effort Time` เพราะจำนวนวันตั้งแต่เริ่มจนจบไม่เท่ากับชั่วโมงที่ลงมือทำงานจริง

### 10.3 โมเดลที่นำมาทดลอง

Regression:
- Baseline เช่น Median / Mean หรือ Dummy Regressor
- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

Classification:
- Baseline Classifier
- Logistic Regression
- Random Forest Classifier

ไม่จำเป็นต้องใช้ทุกโมเดลใน Production ให้ทดลองเปรียบเทียบและเลือกตามผลการประเมิน

### 10.4 Metrics

Regression:
- MAE
- RMSE
- R-squared (R²)

Classification:
- Precision
- Recall
- F1-score
- ROC-AUC หรือ PR-AUC ตามลักษณะและความสมดุลของข้อมูล

### 10.5 Data Collection และการประเมิน

- เริ่มเก็บข้อมูลเมื่อ Task และ Time Tracking ใช้งานได้
- ออกแบบ Data Dictionary และนิยาม Label ให้ชัดเจน
- เป้าหมายเบื้องต้น 300–500 Task Records เป็นเป้าหมายสำหรับวางแผน ไม่ใช่จำนวนขั้นต่ำที่รับประกันคุณภาพโมเดล
- ตรวจสอบ Missing Values, Outliers และความสอดคล้องของข้อมูล
- แบ่ง Train / Validation / Test โดยคำนึงถึงเวลาและลำดับเหตุการณ์
- ป้องกัน Data Leakage: ห้ามใช้ข้อมูลที่เกิดหลังเวลาทำนายเป็น Feature
- แยกข้อมูลจริงและข้อมูลสังเคราะห์ให้ชัดเจน
- หากข้อมูลจริงไม่เพียงพอ ให้รายงานข้อจำกัดและใช้ Baseline อย่างตรงไปตรงมา
- ไม่อ้างว่า AI ลดเวลาทำงานได้จริงหากไม่มีการทดลองก่อนและหลังรองรับ
- กำหนดนโยบายความยินยอมและการแยกข้อมูล Workspace ก่อนนำข้อมูลไปใช้ฝึกโมเดล

---

## 11. Development Roadmap

> แผนนี้ตั้งอยู่บนสมมติฐานว่ากำหนดส่งคือเดือนตุลาคม 2027 ต้องปรับตามวันส่งจริงและปฏิทินของสถาบัน

| ช่วงเวลา | งานหลัก | Dev 1 | Dev 2 |
|---|---|---|---|
| ธ.ค. 2026 – ม.ค. 2027 | Research & Design | Auth/Workspace UI Design, Requirements | Project/Task Design, ERD ร่วม |
| ก.พ. – มี.ค. 2027 | Foundation | Auth, Workspace, Members, Permission | Project Module, API Integration |
| เม.ย. – พ.ค. 2027 | Core Management | เชื่อม Workspace/Permission, Invitation และ Notification Contract | Task, Workflow, Kanban, Review/Approval, Time Tracking |
| มิ.ย. 2027 | SaaS & Analytics | Subscription, Trial, Billing Logic, In-App Notification UI | Analytics API, Dataset Preparation, Notification Events |
| ก.ค. – ส.ค. 2027 | AI Development | AI Visualization, Data Quality Support | Train/Evaluate Models, Prediction API |
| ก.ย. 2027 | Testing & Evaluation | UX Testing, Permission/Billing Testing | AI Evaluation, Backend/Integration Testing |
| ต.ค. 2027 | Final Delivery | UI Fix, Demo, Presentation | Deployment, Model Report, Presentation |

### Milestones ที่ควรยึด

- **Milestone 1:** Frontend และ Backend รันได้ พร้อมเอกสาร Architecture/API
- **Milestone 2:** สมัครสมาชิกและสร้าง Workspace ได้
- **Milestone 3:** สร้าง Project และ Task ได้
- **Milestone 4:** Kanban, Workflow, Review/Approval, Notification และ Time Tracking ใช้งานได้
- **Milestone 5:** Subscription และ Package Limit ทำงานได้
- **Milestone 6:** Dataset พร้อมและมี Baseline Model
- **Milestone 7:** AI Model ผ่านการประเมินและเชื่อมกับ Web
- **Milestone 8:** User Testing, รายงาน และ Final Demo เสร็จ

ควรทำ Core System ให้ใช้งานได้ก่อน แล้วเริ่มเก็บข้อมูล AI ทันที ไม่ควรรอจนระบบทั้งหมดเสร็จ

---

## 12. Git และการทำงานร่วมกัน

### 12.1 Branch Strategy

- `main`: โค้ดที่ผ่านการทดสอบและพร้อมใช้งาน
- `develop`: รวมงานระหว่างพัฒนา (ใช้ถ้าทีมต้องการ)
- `feature/<name>`: Branch สำหรับแต่ละ Feature
- `fix/<name>`: Branch สำหรับแก้ Bug

ตัวอย่าง:

```text
feature/auth-register
feature/workspace-management
feature/kanban-board
feature/task-time-tracking
feature/ai-estimation
fix/task-status-update
```

### 12.2 กติกา

1. ห้าม Push งานที่ยังไม่ทดสอบเข้า `main` โดยตรง
2. ใช้ Pull Request ก่อน Merge
3. แต่ละ PR อธิบายสิ่งที่เปลี่ยนและวิธีทดสอบ
4. แจ้งอีกคนก่อนแก้ API Contract หรือ Database Schema
5. ห้าม Commit `.env` หรือ Secret ลง Git
6. เก็บ `.env.example` ไว้เป็นตัวอย่างชื่อตัวแปร
7. ใช้ Migration สำหรับการเปลี่ยน Database Schema
8. Review งานข้าม Module อย่างน้อยหนึ่งคนก่อน Merge

### 12.3 Definition of Done

Feature จะถือว่าเสร็จเมื่อ:

- ทำงานได้ตาม Acceptance Criteria
- ตรวจสอบ Permission ที่ Backend แล้ว
- จัดการ Error Case พื้นฐาน
- มี Test ตามความเหมาะสม
- Frontend/Backend ใช้ Contract ตรงกัน
- อัปเดตเอกสารที่เกี่ยวข้อง
- ผ่าน Code Review และ Merge แล้ว

---

## 13. API Contract เบื้องต้น

ตัวอย่าง Endpoint ที่คาดว่าจะมี (ต้องปรับตาม API Design จริง)

| Method | Endpoint | หน้าที่ | Owner |
|---|---|---|---|
| POST | `/api/v1/auth/register` | สมัครสมาชิก | Dev 1 |
| POST | `/api/v1/auth/login` | เข้าสู่ระบบ | Dev 1 |
| GET | `/api/v1/workspaces` | ดู Workspace | Dev 1 |
| POST | `/api/v1/workspaces` | สร้าง Workspace | Dev 1 |
| GET | `/api/v1/workspaces/{id}/members` | ดูสมาชิก | Dev 1 |
| POST | `/api/v1/workspaces/{id}/invitations` | เชิญสมาชิก | Dev 1 |
| POST | `/api/v1/invitations/accept` | ตอบรับคำเชิญ | Dev 1 |
| GET | `/api/v1/notifications` | ดูการแจ้งเตือน | Dev 2 |
| PATCH | `/api/v1/notifications/{id}/read` | ทำเครื่องหมายว่าอ่านแล้ว | Dev 2 |
| POST | `/api/v1/projects` | สร้าง Project | Dev 2 |
| GET | `/api/v1/projects` | ดู Project | Dev 2 |
| POST | `/api/v1/tasks` | สร้าง Task | Dev 2 |
| PATCH | `/api/v1/tasks/{id}` | แก้ไข Task | Dev 2 |
| POST | `/api/v1/tasks/{id}/submit-review` | ส่ง Task ให้ตรวจสอบ | Dev 2 |
| POST | `/api/v1/tasks/{id}/reviews` | บันทึกผลตรวจสอบ/อนุมัติ/ส่งกลับแก้ไข | Dev 2 |
| POST | `/api/v1/tasks/{id}/attachments` | แนบไฟล์ (ถ้ารองรับ) | Dev 2 |
| POST | `/api/v1/tasks/{id}/time-logs` | บันทึกเวลา | Dev 2 |
| GET | `/api/v1/subscriptions/current` | ดู Subscription | Dev 1 |
| POST | `/api/v1/ai/estimate` | ประเมินเวลา | Dev 2 |
| POST | `/api/v1/ai/delay-risk` | ประเมินความเสี่ยง | Dev 2 |
| GET | `/api/v1/ai/recommendations` | ดูคำแนะนำ | Dev 2 |

ทุก Endpoint ที่เกี่ยวข้องกับ Workspace ต้องตรวจว่าผู้เรียกมีสิทธิ์เข้าถึง Workspace และ Resource นั้นจริง

---

## 14. Testing และเกณฑ์ความสำเร็จ

### 14.1 System Testing

- Authentication Tests
- Workspace Isolation Tests
- Role & Permission Tests
- Project / Task CRUD Tests
- Workflow Transition Tests
- Review / Approval / Changes Requested Tests
- Invitation Expiry / Acceptance Tests
- Notification Event Creation / Read Status Tests
- Notification Permission / Workspace Isolation Tests
- Drag & Drop State Persistence
- Time Tracking Tests
- Subscription Limit Tests
- Trial Expiration Tests
- Upgrade / Downgrade Tests
- API Validation และ Error Handling

### 14.2 AI Evaluation

- เปรียบเทียบโมเดลกับ Baseline
- รายงาน MAE / RMSE / R² สำหรับ Regression
- รายงาน Precision / Recall / F1 และ AUC สำหรับ Classification
- ตรวจ Data Leakage และ Class Imbalance
- วิเคราะห์ Error และข้อจำกัดของ Dataset
- บันทึก Model Version และพารามิเตอร์การทดลอง

### 14.3 User Evaluation

- ทดลองใช้งานกับกลุ่มตัวอย่างที่เหมาะสม
- ประเมินความง่ายในการใช้งาน
- ประเมินความถูกต้องและความครบถ้วนของฟังก์ชัน
- เก็บข้อเสนอแนะและสรุปผล
- หากต้องการพิสูจน์ว่าคำแนะนำ AI ช่วยลดเวลา ต้องออกแบบการทดลองเปรียบเทียบที่เหมาะสม ไม่ควรสรุปจากความพึงพอใจเพียงอย่างเดียว

---

## 15. การเทียบกับ Proposal เดิม (Proposal Alignment)

Proposal เดิมใช้ชื่อ **Content Production Management System** และกำหนดแนวคิดเกี่ยวกับการจัดการ Idea/Content การแบ่งงาน การตรวจสอบและอนุมัติ การแจ้งเตือน การทำงานแบบ Freelancer/Team และการวิเคราะห์ข้อมูล (อ้างอิง Draftly-Proposal.pdf หน้า 2–7) Blueprint ปัจจุบันเปลี่ยนขอบเขตผลิตภัณฑ์เป็นระบบบริหารโปรเจกต์และงานทั่วไป จึงควรเก็บเฉพาะแนวคิดที่นำไปใช้ได้โดยไม่ผูกกับงานสื่อ

| แนวคิดใน Proposal เดิม | แนวทางใน Blueprint ปัจจุบัน |
|---|---|
| Idea / Content | Project / Task / Initiative (ไม่บังคับให้มี Content entity) |
| Content Type | Project Type / Task Type ที่ผู้ใช้กำหนดได้ |
| Freelancer | Solo Workspace |
| Manager | Workspace Owner/Admin หรือ Project Manager ตามขอบเขตสิทธิ์ |
| Production Member | Project Member |
| ตรวจสอบและอนุมัติชิ้นงาน | Task Review & Approval |
| ส่งงานกลับไปแก้ไข | Changes Requested |
| แจ้งเตือนความเคลื่อนไหว | In-App Notifications |
| กำหนดตารางเผยแพร่ | Project Schedule / Milestone / Due Date |
| ประวัติการดำเนินงาน | Activity Log / Status History |
| Data Mining ระดับบุคคลและทีม | Descriptive Analytics และ Machine Learning |

**สิ่งที่เปลี่ยนจาก Proposal เดิมและต้องแก้ในเอกสารทางการ:** ชื่อโครงงาน ความเป็นมา วัตถุประสงค์ ขอบเขต Functional/Non-Functional Requirements แพลตฟอร์ม เทคโนโลยี และประโยชน์ที่คาดว่าจะได้รับ ต้องสอดคล้องกับระบบบริหารโปรเจกต์ทั่วไป ไม่ควรส่งเอกสาร Proposal เดิมที่ยังระบุ Content Production เป็นชื่อหรือวัตถุประสงค์หลักโดยไม่ปรับแก้

**ความแตกต่างด้านวิชาการ:** Proposal เดิมระบุแนวคิด Data Mining สำหรับวิเคราะห์เวลาและรูปแบบงาน ส่วน Blueprint ใหม่ขยายเป็น Machine Learning เพื่อทำนายระยะเวลาและความเสี่ยง การขยายนี้เป็นแนวทางวิจัยใหม่ที่ต้องกำหนด Dataset, Label, วิธีทดลอง และ Metrics เพิ่มเติม ไม่ใช่สิ่งที่ Proposal เดิมระบุไว้อยู่แล้ว

---

## 16. Open Decisions — เรื่องที่ยังต้องยืนยัน

รายการเหล่านี้ยังไม่ควรถือเป็นข้อกำหนดสุดท้าย

### Product / UX

- ชื่อผลิตภัณฑ์และ Branding
- จะให้ Project Manager เป็นบทบาทระดับ Project เท่านั้นหรือมีสิทธิ์เริ่มต้นจาก Workspace Role
- Review & Approval ใช้สถานะมาตรฐานชุดเดียวหรือปรับ Workflow ต่อ Project
- In-App Notification ต้องมีรายการประเภทใดบ้างใน MVP
- Invite Link/Code จะหมดอายุในกี่วัน และใช้ได้กี่ครั้ง
- MVP จะรองรับ External Link อย่างเดียวหรือรวม File Upload ด้วย
- หากทำ File Upload จะใช้ Local Storage ในการทดสอบ หรือ Object Storage แบบใด
- Project Template / Workflow Template จะอยู่ในรุ่นส่งมอบหรือไม่
- Milestone จะรวมใน MVP หรือเป็น Should Have
- รูปแบบ Dashboard และ Design System
- ต้องมี Timeline และ Calendar ในรุ่นส่งมอบหรือไม่
- Project Visibility: Private เป็นค่าเริ่มต้น หรือสมาชิก Workspace เห็นทุก Project
- สมาชิก Viewer นับเป็น Seat หรือไม่

### Subscription

- ราคาต่อปีของ Plus และ Team
- ราคา Additional Member
- เพดานสมาชิกสูงสุดของ Plus และ Team
- Free Trial ให้ Team Features ทั้งหมดหรือเฉพาะบางส่วน
- หนึ่ง Workspace ทดลองได้หนึ่งครั้งหรือไม่
- Grace Period หลังหมด Trial / Subscription
- กติกา Proration และ Refund
- Payment Sandbox หรือ Simulation แบบใดเหมาะกับการสาธิต

### AI / Research

- นิยาม Task Type และ Complexity
- นิยามกลุ่มตัวอย่าง/พื้นที่ศึกษาให้ชัดเจน เช่น ทีมขนาดเล็ก กลุ่มนักศึกษา หรือผู้ใช้รายบุคคล
- ใช้ Lead Time หรือ Effort Time เป็น Target หลัก (ข้อเสนอปัจจุบันคือ Lead Time)
- นิยามงานล่าช้า (Delay Label)
- กลุ่มตัวอย่างและวิธีเก็บข้อมูล
- นโยบายความยินยอมและ Privacy สำหรับ Dataset
- จำนวนข้อมูลจริงที่เก็บได้และความเหมาะสมของโมเดล

### Schedule

- ยืนยันปีและวันส่งโครงงานที่แน่นอนในเดือนตุลาคม
- วันสอบหรือวันส่งรายงานฉบับสมบูรณ์
- วันเริ่มทดสอบกับผู้ใช้

---

## 17. Next Steps — เริ่มทำใน VS Code ตามลำดับ

1. สร้าง GitHub Repository กลาง
2. สร้างโฟลเดอร์ `frontend/`, `backend/`, `docs/` และไฟล์ตั้งค่าพื้นฐาน
3. สร้าง React + Vite + TypeScript ให้รันได้
4. สร้าง FastAPI ให้รันได้และเปิด Swagger UI ได้
5. เตรียม PostgreSQL (รันแบบ Native บนเครื่องผ่าน localhost:5432 เป็นหลัก หรือผ่าน Docker Compose เป็นทางเลือก) และทดสอบ Database Connection
6. เขียน `docs/system-architecture.md`
7. ออกแบบ ERD และ Data Dictionary
8. เขียน API Contract ระหว่าง Dev 1 และ Dev 2
9. แบ่ง Feature Branch และเริ่ม Authentication / Workspace / Project
10. พัฒนา Task และ Time Tracking เพื่อเริ่มเก็บข้อมูล AI

**กติกาการพัฒนา:** อย่าสั่ง AI Coding Assistant ให้สร้างทุกระบบพร้อมกัน ให้ทำทีละ Module โดยเริ่มจากโครงสร้างพื้นฐาน ทดสอบให้ผ่าน แล้วจึงเพิ่ม Feature ถัดไป

---

## 18. สรุปแนวทางที่ตกลงกัน

- ผลิตภัณฑ์: Jira-inspired General-Purpose Project Management System
- Platform ระยะแรก: Responsive Web Application
- Desktop: ใช้งานผ่าน Browser ไม่ทำ Desktop Software
- Mobile: พัฒนาด้วย React Native + Expo ภายหลัง
- Frontend: React + Vite + TypeScript
- Backend: Python + FastAPI
- Database: PostgreSQL (รันแบบ Native บนเครื่องเป็นหลัก และมี Docker Compose เป็นทางเลือก)
- ORM / Migration: SQLAlchemy + Alembic
- AI: pandas + scikit-learn
- Architecture: Modular Monolith
- ทีม: Developer 1 ดูแล Platform & SaaS; Developer 2 ดูแล Project Management & AI
- Research Highlight: Task Time Estimation, Delay Risk Prediction และ Workflow Recommendation
- กำหนดส่ง: เดือนตุลาคม โดยปี 2027 เป็นสมมติฐานที่ต้องยืนยัน

เอกสารนี้เป็นจุดเริ่มต้นสำหรับ System Design และการขึ้นโครง VS Code ไม่ใช่ข้อกำหนดทางเทคนิคขั้นสุดท้าย ทุก Open Decision ต้องได้รับการตกลงก่อนลงรายละเอียด Implementation
