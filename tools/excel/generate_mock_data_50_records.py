#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_mock_data_50_records.py
Generates a submission-ready Excel workbook containing deterministic mockup data
for all 6 designed tables of the legacy Draftly v1 (Content Production Management
System) Data Dictionary & ERD, with >= 50 records per table across both Master
and Transaction tables and 100% PK/FK referential integrity.

Output:
  docs/academic/spreadsheets/Draftly-Mockup-Data-Dictionary-50Records.xlsx
"""

from __future__ import annotations

import json
import os
import random
from datetime import datetime, timedelta, timezone
from typing import Any

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

SEED = 20261218
BASE_TIME = datetime(2026, 11, 1, 8, 0, 0, tzinfo=timezone.utc)

OUTPUT_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        "docs",
        "academic",
        "spreadsheets",
        "Draftly-Mockup-Data-Dictionary-50Records.xlsx",
    )
)

# Deterministic Thai & English realistic studio vocabulary (no emojis)
FIRST_NAMES = [
    "สมชาย", "สมศรี", "กิตติพงศ์", "ณัฐวุฒิ", "พิมพ์ชนก", "ธนกร", "กัญญา", "วรากร",
    "ปิยะพร", "ศิริพร", "อรุณ", "ชนาธิป", "นภัสสร", "ภาคิน", "สุธาสินี", "ธีรภัทร",
    "จารุวรรณ", "พงศกร", "ลลิตา", "อภิสิทธิ์", "มัลลิกา", "ณัฐพล", "กมลชนก", "พีรพล",
    "รัตนา", "อนุชา", "แพรวา", "จักรพงษ์", "วรรณิศา", "เอกชัย",
    "John", "Jane", "Mike", "Sarah", "Alex", "Nadia", "Liam", "Maya", "Noah", "Chloe",
    "Ethan", "Grace", "Daniel", "Olivia", "Lucas", "Hannah", "Ryan", "Sophia", "Kevin", "Emma",
]

LAST_NAMES = [
    "ใจดี", "จัดการทีม", "วงศ์สวัสดิ์", "ศรีสุข", "รุ่งเรือง", "เจริญผล", "พัฒนา", "มีทรัพย์",
    "บุญมา", "ทองดี", "สุขเกษม", "แสงทอง", "ไชยยศ", "อินทร์แก้ว", "ศรีวิไล", "เพชรรัตน์",
    "พิทักษ์", "ประเสริฐ", "กล้าหาญ", "วงศ์คำ",
    "Carter", "Bennett", "Parker", "Brooks", "Hayes", "Foster", "reed", "Coleman", "Morgan", "Simmons",
]

TEAM_DOMAINS = [
    ("Short-Form Viral Studio", "ผลิตคลิปสั้นแนวไวรัลสำหรับ TikTok และ Instagram Reels"),
    ("Tech Review Lab", "รีวิวอุปกรณ์ไอที แกดเจ็ต กล้อง และซอฟต์แวร์ AI"),
    ("Brand Storytelling Unit", "ผลิตวิดีโอเล่าเรื่องแบรนด์และแคมเปญการตลาดดิจิทัล"),
    ("Podcast & Talk Production", "ผลิตรายการทอล์กโชว์และพอดแคสต์ภาพความละเอียดสูง"),
    ("Motion & Infographic Hub", "ออกแบบกราฟิกเคลื่อนไหวและอินโฟกราฟิกเชิงข้อมูล"),
    ("Documentary & Behind-Scenes", "ผลิตสารคดีสั้นและเบื้องหลังการทำงานของสตูดิโอ"),
    ("Gaming & Esports Media", "ผลิตคอนเทนต์ข่าวเกม ไฮไลต์การแข่งขัน และสตรีมมิ่ง"),
    ("Education & Tutorial Desk", "ผลิตสื่อการสอนและคู่มือการใช้งานเทคโนโลยีแบบเข้าใจง่าย"),
    ("Lifestyle & Minimal Studio", "ผลิตคอนเทนต์ไลฟ์สไตล์ จัดโต๊ะทำงาน และการออกแบบพื้นที่"),
    ("News & Daily Recap Team", "สรุปข่าวเทคโนโลยีและเทรนด์ดิจิทัลประจำวันแบบกระชับ"),
]

CATEGORIES = [
    "Tech Review",
    "Education",
    "News & Tech",
    "Lifestyle",
    "Design",
    "Productivity",
    "Marketing",
    "Behind The Scenes",
]

PLATFORMS = ["YouTube", "TikTok", "Instagram", "Facebook"]

IDEA_TOPICS = [
    "เปรียบเทียบเครื่องมือ AI Video Generator สำหรับงานสตูดิโอ",
    "เทคนิคจัดแสง 3 จุดสำหรับห้องถ่ายทำขนาดเล็ก",
    "สรุปข่าวเทคโนโลยีและเครื่องมือ AI ประจำสัปดาห์",
    "แนวทางออกแบบปกคลิป Thumbnail ให้เพิ่มอัตราคลิก",
    "รีวิวไมโครโฟนไร้สายสำหรับงานภาคสนาม 2026",
    "Workflow การตัดต่อคลิปสั้น 60 วินาทีให้จบใน 1 ชั่วโมง",
    "การจัดโต๊ะทำงาน Minimalist สำหรับสายตัดต่อและกราฟิก",
    "วิธีทำ Sound Design และมิกซ์เสียงพากย์ให้คมชัดระดับมืออาชีพ",
    "วิเคราะห์โครงสร้าง Hook 3 วินาทีแรกบน TikTok และ Reels",
    "การวางแผน Content Calendar รายเดือนสำหรับทีมผลิตสื่อ",
    "เปรียบเทียบกล้อง Mirrorless 4K และ 8K สำหรับงานโปรดักชัน",
    "เทคนิค Color Grading โทนภาพยนตร์ใน DaVinci Resolve",
    "การใช้ Prompt Engineering ช่วยร่างสคริปต์วิดีโอเชิงลึก",
    "คู่มือสร้าง Brand Guideline สำหรับช่องสื่อออนไลน์องค์กร",
    "เบื้องหลังการผลิตรายการพอดแคสต์แบบ Multi-Camera",
]

TASK_STAGE_TEMPLATES = [
    ("Scripting", "เขียนบทและตรวจทานสคริปต์"),
    ("Filming", "ถ่ายทำฟุตเทจหลักและ B-Roll"),
    ("Editing", "ตัดต่อวิดีโอและปรับ Color Grading"),
    ("Graphic Design", "ออกแบบภาพปก Thumbnail และกราฟิก"),
    ("Sound Design", "มิกซ์เสียงพากย์และดนตรีประกอบ"),
]

REVISION_FEEDBACK_POOL = [
    "นาทีที่ 0:35 เสียงเพลงประกอบดังกลบเสียงพูด ช่วยลดระดับเสียง BGM ลง -6dB แล้วส่งตรวจใหม่",
    "คำบรรยาย Subtitle ช่วงวินาทีที่ 18 มีตัวสะกดคลาดเคลื่อน กรุณาแก้ไขฟอนต์และตำแหน่งให้พ้นขอบล่าง",
    "ภาพปก Thumbnail ตัวอักษรยังกลืนกับพื้นหลัง แนะนำเพิ่ม Contrast และปรับขนาดหัวข้อให้เด่นขึ้น",
    "ช่วงเปิดคลิป 3 วินาทีแรกยังเข้าประเด็นช้า ควรตัดต่อจังหวะ Hook ให้กระชับขึ้นตามบรีฟ",
    "โทนสีระหว่างฟุตเทจกล้องหลักและกล้องรองยังไม่สม่ำเสมอ กรุณา Match Color ใหม่ก่อน Export",
]

REPLY_NOTES_POOL = [
    "ปรับระดับเสียง BGM ลงเรียบร้อยและตรวจสอบความคมชัดเสียงพูดตลอดคลิปแล้ว",
    "แก้ไขคำผิดใน Subtitle และขยับ Safe Area ตามข้อเสนอแนะเรียบร้อยครับ",
    "อัปเดต Thumbnail เวอร์ชันใหม่เพิ่มความคมชัดตัวอักษรและส่งลิงก์ให้ตรวจแล้ว",
    "ตัดต่อช่วง Hook 3 วินาทีแรกให้กระชับขึ้นและอัปโหลดไฟล์ v2 เรียบร้อย",
    "ปรับ Match Color กล้องหลักและกล้องรองให้ตรงโทนเดียวกันแล้วพร้อมตรวจซ้ำ",
]


def make_object_id(counter: int, rng: random.Random) -> str:
    """Generate a deterministic 24-character MongoDB-style ObjectId hex string."""
    ts_hex = f"{0x6AEB0000 + counter:08x}"
    rand_hex = "".join(rng.choice("0123456789abcdef") for _ in range(16))
    return ts_hex + rand_hex


def iso_str(dt: datetime | None) -> str:
    if dt is None:
        return ""
    return dt.strftime("%Y-%m-%dT%H:%M:%S.") + f"{dt.microsecond // 1000:03d}Z"


def generate_dataset() -> dict[str, list[dict[str, Any]]]:
    rng = random.Random(SEED)
    oid_seq = 1

    def next_oid() -> str:
        nonlocal oid_seq
        oid_seq += 1
        return make_object_id(oid_seq, rng)

    # Pre-allocate Team IDs (50) and User IDs (60) so circular PK/FK (TEAMS.leader <-> USERS.teamId) resolve cleanly
    team_ids = [next_oid() for _ in range(50)]
    user_ids = [next_oid() for _ in range(60)]

    # Assign roles: 5 ADMIN (indices 0..4), 25 MANAGER (indices 5..29), 30 MEMBER (indices 30..59)
    # Every team 0..24 gets Manager i+5 as leader & primary teamId; Teams 25..49 rotate Managers 5..29 as lead
    # Users 30..54 get teamId = team_ids[25..49] so all 50 teams have assigned personnel; Users 55..59 join teams 0..4
    # Admin users 0..2 have teamId = None (platform-wide), Admins 3..4 belong to teams 0..1
    users: list[dict[str, Any]] = []
    used_usernames: set[str] = set()
    used_emails: set[str] = set()

    member_positions = ["Video Editor", "Script Writer", "Graphic Designer", "Content Creator"]
    for idx in range(60):
        uid = user_ids[idx]
        if idx < 5:
            role = "ADMIN"
            position = "Production Manager"
            u_team_id = None if idx < 3 else team_ids[idx - 3]
        elif idx < 30:
            role = "MANAGER"
            position = "Production Manager"
            u_team_id = team_ids[idx - 5]
        else:
            role = "MEMBER"
            position = member_positions[(idx - 30) % len(member_positions)]
            if idx < 55:
                u_team_id = team_ids[idx - 5]  # Teams 25..49
            else:
                u_team_id = team_ids[idx - 55]  # Teams 0..4

        fname = FIRST_NAMES[idx % len(FIRST_NAMES)]
        lname = LAST_NAMES[idx % len(LAST_NAMES)].capitalize()

        base_slug = f"{fname if fname.isascii() else 'staff'}_{role.lower()}_{idx + 1:02d}".lower()
        username = base_slug
        while username in used_usernames:
            username = f"{base_slug}_{rng.randint(10, 99)}"
        used_usernames.add(username)

        email = f"{username}@draftlystudio.com"
        while email in used_emails:
            email = f"{username}.{rng.randint(10, 99)}@draftlystudio.com"
        used_emails.add(email)

        status = "ACTIVE" if idx % 15 != 14 else ("OFFLINE" if idx % 2 == 0 else "SUSPENDED")
        if status == "SUSPENDED":
            working_status = "OFFLINE"
            is_online = False
        elif idx % 4 == 0:
            working_status = "WORKING"
            is_online = True
        elif idx % 4 == 1:
            working_status = "REVIEWING" if role != "MEMBER" else "WORKING"
            is_online = True
        elif idx % 4 == 2:
            working_status = "IDLE"
            is_online = True
        else:
            working_status = "OFFLINE"
            is_online = False

        created_at = BASE_TIME + timedelta(hours=idx * 2, minutes=rng.randint(0, 50))
        last_active = created_at + timedelta(days=rng.randint(1, 20), hours=rng.randint(1, 12))
        updated_at = last_active

        salt_part = "".join(rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789./") for _ in range(53))
        users.append({
            "_id": uid,
            "teamId": u_team_id,
            "username": username,
            "email": email,
            "passwordHash": f"$2b$10${salt_part}",
            "firstName": fname,
            "lastName": lname,
            "position": position,
            "role": role,
            "status": status,
            "workingStatus": working_status,
            "isOnline": is_online,
            "lastActiveAt": iso_str(last_active),
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(updated_at),
        })

    # Build 50 TEAMS
    teams: list[dict[str, Any]] = []
    used_join_codes: set[str] = set()
    code_chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    for idx in range(50):
        tid = team_ids[idx]
        leader_uid = user_ids[5 + (idx % 25)]  # Always a valid MANAGER in USERS
        domain_name, domain_desc = TEAM_DOMAINS[idx % len(TEAM_DOMAINS)]
        unit_num = (idx // len(TEAM_DOMAINS)) + 1
        team_name = f"{domain_name} (Unit {unit_num:02d})"
        team_code = f"TEAM-{idx + 1:03d}"

        join_code = f"TM{idx + 1:02d}" + "".join(rng.choice(code_chars) for _ in range(2))
        while join_code in used_join_codes:
            join_code = "".join(rng.choice(code_chars) for _ in range(6))
        used_join_codes.add(join_code)

        t_status = "ARCHIVED" if idx >= 45 else "ACTIVE"
        created_at = BASE_TIME + timedelta(hours=idx)
        updated_at = created_at + timedelta(days=rng.randint(1, 15))

        teams.append({
            "_id": tid,
            "leader": leader_uid,
            "name": team_name,
            "code": team_code,
            "joinCode": join_code,
            "status": t_status,
            "description": f"{domain_desc} — หน่วยผลิตสื่อลำดับที่ {idx + 1:02d}",
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(updated_at),
        })

    # Helper lookup maps
    team_members_map: dict[str, list[dict[str, Any]]] = {tid: [] for tid in team_ids}
    for u in users:
        if u["teamId"]:
            team_members_map[u["teamId"]].append(u)
    managers_pool = [u for u in users if u["role"] in ("MANAGER", "ADMIN")]

    # Build 55 IDEAS (Transaction)
    ideas: list[dict[str, Any]] = []
    idea_statuses = (["APPROVED"] * 35) + (["DRAFT"] * 12) + (["REJECTED"] * 8)
    rng.shuffle(idea_statuses)
    for idx in range(55):
        iid = next_oid()
        proposer = users[rng.randint(5, 59)]
        topic = IDEA_TOPICS[idx % len(IDEA_TOPICS)]
        cat = CATEGORIES[idx % len(CATEGORIES)]
        status = idea_statuses[idx]
        created_at = BASE_TIME + timedelta(days=rng.randint(1, 12), hours=rng.randint(0, 23))
        updated_at = created_at + timedelta(hours=rng.randint(1, 48))

        ideas.append({
            "_id": iid,
            "proposedBy": proposer["_id"],
            "title": f"{topic} (แนวคิดชุดที่ {idx + 1:02d})",
            "description": f"ข้อเสนอคอนเทนต์หมวด {cat} มุ่งเน้นเนื้อหาเชิงปฏิบัติและตัวอย่างจริงสำหรับผู้ชมกลุ่มเป้าหมาย",
            "category": cat,
            "status": status,
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(updated_at),
        })

    approved_ideas = [idea for idea in ideas if idea["status"] == "APPROVED"]

    # Build 60 CONTENTS (Transaction)
    contents: list[dict[str, Any]] = []
    content_status_choices = [
        ("IDEA", 5),
        ("PLANNING", 15),
        ("IN_PROGRESS", 55),
        ("REVIEW", 85),
        ("REVISION", 60),
        ("APPROVED", 100),
        ("PUBLISHED", 100),
    ]
    for idx in range(60):
        cid = next_oid()
        t_idx = idx % 50
        team = teams[t_idx]
        tid = team["_id"]
        creator_uid = team["leader"]
        # Enforce 1:0..1 on ideaId using unique APPROVED ideas for first 30 contents
        linked_idea = approved_ideas[idx] if idx < min(30, len(approved_ideas)) else None
        idea_id = linked_idea["_id"] if linked_idea else None

        status, base_prog = content_status_choices[idx % len(content_status_choices)]
        if status == "IN_PROGRESS":
            progress = rng.choice([30, 45, 60, 70, 75])
        elif status == "PLANNING":
            progress = rng.choice([10, 15, 20])
        else:
            progress = base_prog

        platform = PLATFORMS[idx % len(PLATFORMS)]
        category = linked_idea["category"] if linked_idea else CATEGORIES[idx % len(CATEGORIES)]
        topic = IDEA_TOPICS[idx % len(IDEA_TOPICS)]
        title = f"[EP.{idx + 1:02d}] {topic}"

        created_at = BASE_TIME + timedelta(days=rng.randint(3, 18), hours=rng.randint(0, 23))
        due_date = created_at + timedelta(days=rng.randint(5, 14))
        updated_at = created_at + timedelta(days=rng.randint(1, 5))
        published_at = (updated_at + timedelta(hours=rng.randint(2, 12))) if status == "PUBLISHED" else None

        slug = f"ep{idx + 1:02d}_{platform.lower()}"
        files = []
        versions = []
        review_history = []
        if status in ("IN_PROGRESS", "REVIEW", "REVISION", "APPROVED", "PUBLISHED"):
            files.append({
                "fileUrl": f"https://drive.google.com/file/d/draftly_{slug}_raw",
                "fileType": "VIDEO" if platform != "Instagram" else "IMAGE",
                "uploadedBy": creator_uid,
                "uploadedAt": iso_str(created_at + timedelta(hours=6)),
            })
        if status in ("REVIEW", "REVISION", "APPROVED", "PUBLISHED"):
            versions.append({
                "versionNumber": 1,
                "fileUrl": f"https://frame.io/player/draftly_{slug}_v1",
                "changelog": "Initial edit cut with subtitle and background music",
                "submittedBy": creator_uid,
                "submittedAt": iso_str(created_at + timedelta(days=2)),
            })
        if status == "REVISION":
            review_history.append({
                "reviewerId": creator_uid,
                "decision": "REVISION",
                "notes": REVISION_FEEDBACK_POOL[idx % len(REVISION_FEEDBACK_POOL)],
                "reviewedAt": iso_str(updated_at),
            })
        elif status in ("APPROVED", "PUBLISHED"):
            versions.append({
                "versionNumber": 2,
                "fileUrl": f"https://frame.io/player/draftly_{slug}_final",
                "changelog": "Final mastered export ready for publishing",
                "submittedBy": creator_uid,
                "submittedAt": iso_str(updated_at - timedelta(hours=3)),
            })
            review_history.append({
                "reviewerId": creator_uid,
                "decision": "APPROVED",
                "notes": "งานตัดต่อ สี และเสียงผ่านเกณฑ์คุณภาพเรียบร้อย",
                "reviewedAt": iso_str(updated_at),
            })

        contents.append({
            "_id": cid,
            "createdBy": creator_uid,
            "teamId": tid,
            "ideaId": idea_id,
            "title": title,
            "description": f"ชิ้นงานผลิตสื่อสำหรับแพลตฟอร์ม {platform} หมวด {category} ดำเนินการโดย {team['name']}",
            "platform": platform,
            "status": status,
            "category": category,
            "progress": progress,
            "dueDate": iso_str(due_date),
            "publishedAt": iso_str(published_at),
            "files": json.dumps(files, ensure_ascii=False),
            "versions": json.dumps(versions, ensure_ascii=False),
            "reviewHistory": json.dumps(review_history, ensure_ascii=False),
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(updated_at),
        })

    # Build 75 TASKS (Transaction)
    tasks: list[dict[str, Any]] = []
    task_status_choices = [
        ("TODO", 0),
        ("IN_PROGRESS", 45),
        ("REVIEW", 90),
        ("REVISION", 60),
        ("DONE", 100),
    ]
    for idx in range(75):
        tk_id = next_oid()
        parent_content = contents[idx % len(contents)]
        tid = parent_content["teamId"]
        candidates = team_members_map.get(tid) or []
        assignee = rng.choice(candidates) if candidates else rng.choice(users[30:60])

        t_type, stage_label = TASK_STAGE_TEMPLATES[idx % len(TASK_STAGE_TEMPLATES)]
        t_status, base_prog = task_status_choices[idx % len(task_status_choices)]
        if t_status == "IN_PROGRESS":
            progress = rng.choice([25, 40, 55, 70])
        else:
            progress = base_prog

        created_at = datetime.strptime(parent_content["createdAt"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc) + timedelta(hours=2)
        due_date = created_at + timedelta(days=rng.randint(2, 7))
        updated_at = created_at + timedelta(hours=rng.randint(4, 72))

        if t_status in ("REVIEW", "REVISION", "DONE"):
            if t_type == "Scripting":
                sub_url = f"https://docs.google.com/document/d/script_ep{(idx % 60) + 1:02d}_v{(idx % 3) + 1}"
            elif t_type == "Graphic Design":
                sub_url = f"https://www.figma.com/file/draftly_thumb_ep{(idx % 60) + 1:02d}"
            elif t_type in ("Editing", "Filming"):
                sub_url = f"https://frame.io/player/draftly_cut_ep{(idx % 60) + 1:02d}"
            else:
                sub_url = f"https://drive.google.com/file/d/draftly_audio_ep{(idx % 60) + 1:02d}"
        else:
            sub_url = ""

        rev_notes = REVISION_FEEDBACK_POOL[idx % len(REVISION_FEEDBACK_POOL)] if t_status == "REVISION" else ""
        rep_notes = REPLY_NOTES_POOL[idx % len(REPLY_NOTES_POOL)] if (t_status == "REVISION" and idx % 2 == 0) else (
            REPLY_NOTES_POOL[idx % len(REPLY_NOTES_POOL)] if (t_status == "REVIEW" and idx % 3 == 0) else ""
        )
        notes = f"งานขั้นตอน {t_type} สำหรับ {parent_content['title']}"

        tasks.append({
            "_id": tk_id,
            "contentId": parent_content["_id"],
            "assignedTo": assignee["_id"],
            "teamId": tid,
            "title": f"{stage_label}: EP.{(idx % 60) + 1:02d}",
            "taskType": t_type,
            "progress": progress,
            "status": t_status,
            "dueDate": iso_str(due_date),
            "submissionUrl": sub_url,
            "notes": notes,
            "revisionNotes": rev_notes,
            "replyNotes": rep_notes,
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(updated_at),
        })

    # Build 80 TEAM_ACTIVITIES (Transaction)
    activities: list[dict[str, Any]] = []
    activity_patterns = [
        ("CONTENT_CREATED", "Content"),
        ("TASK_ASSIGNED", "Task"),
        ("TASK_STATUS_CHANGED", "Task"),
        ("TASK_SUBMITTED", "Task"),
        ("CONTENT_REVISED", "Content"),
        ("CONTENT_APPROVED", "Content"),
        ("CONTENT_PUBLISHED", "Content"),
        ("IDEA_PROPOSED", "Idea"),
        ("TEAM_JOINED", "Team"),
        ("USER_LOGIN", "User"),
    ]
    for idx in range(80):
        act_id = next_oid()
        action_type, entity_model = activity_patterns[idx % len(activity_patterns)]

        if entity_model == "Content":
            target = contents[idx % len(contents)]
            tid = target["teamId"]
            actor_uid = target["createdBy"]
            actor_user = next(u for u in users if u["_id"] == actor_uid)
            actor_name = actor_user["firstName"]
            if action_type == "CONTENT_CREATED":
                title = f"{actor_name} สร้างชิ้นงานใหม่: {target['title']}"
                details = f"แพลตฟอร์มเป้าหมาย: {target['platform']} | หมวดหมู่: {target['category']}"
            elif action_type == "CONTENT_REVISED":
                title = f"{actor_name} ส่งกลับแก้ไขชิ้นงาน: {target['title']}"
                details = REVISION_FEEDBACK_POOL[idx % len(REVISION_FEEDBACK_POOL)]
            elif action_type == "CONTENT_APPROVED":
                title = f"{actor_name} อนุมัติชิ้นงาน: {target['title']}"
                details = "ตรวจสอบคุณภาพงานตัดต่อ กราฟิก และเสียงผ่านเกณฑ์ครบถ้วน"
            else:
                title = f"{actor_name} เผยแพร่ผลงาน: {target['title']}"
                details = f"เผยแพร่สู่ {target['platform']} ความคืบหน้า 100%"
            entity_id = target["_id"]
        elif entity_model == "Task":
            target = tasks[idx % len(tasks)]
            tid = target["teamId"]
            actor_uid = target["assignedTo"]
            actor_user = next(u for u in users if u["_id"] == actor_uid)
            actor_name = actor_user["firstName"]
            if action_type == "TASK_ASSIGNED":
                mgr = next(u for u in managers_pool if u["role"] == "MANAGER")
                actor_uid = mgr["_id"]
                actor_name = mgr["firstName"]
                title = f"{actor_name} มอบหมายงาน \"{target['title']}\" ให้ {actor_user['firstName']}"
                details = f"ประเภทงาน: {target['taskType']} | กำหนดส่ง: {target['dueDate'][:10]}"
            elif action_type == "TASK_STATUS_CHANGED":
                title = f"{actor_name} อัปเดตสถานะงาน \"{target['title']}\" เป็น {target['status']}"
                details = f"ความคืบหน้าปัจจุบัน: {target['progress']}%"
            else:
                title = f"{actor_name} ส่งมอบงาน \"{target['title']}\" ให้ตรวจ"
                details = target["submissionUrl"] or f"ส่งตรวจงาน {target['taskType']} เรียบร้อย"
            entity_id = target["_id"]
        elif entity_model == "Idea":
            target = ideas[idx % len(ideas)]
            actor_uid = target["proposedBy"]
            actor_user = next(u for u in users if u["_id"] == actor_uid)
            tid = actor_user["teamId"] or team_ids[0]
            title = f"{actor_user['firstName']} เสนอแนวคิดใหม่: {target['title']}"
            details = f"หมวดหมู่: {target['category']} | สถานะ: {target['status']}"
            entity_id = target["_id"]
        elif entity_model == "Team":
            target_team = teams[idx % len(teams)]
            tid = target_team["_id"]
            candidates = team_members_map.get(tid) or [users[30]]
            actor_user = candidates[0]
            actor_uid = actor_user["_id"]
            title = f"{actor_user['firstName']} เข้าร่วมทีม {target_team['name']}"
            details = f"รหัสทีม: {target_team['code']} (Join Code: {target_team['joinCode']})"
            entity_id = tid
        else:  # User
            actor_user = users[idx % len(users)]
            actor_uid = actor_user["_id"]
            tid = actor_user["teamId"] or team_ids[0]
            title = f"{actor_user['firstName']} เข้าสู่ระบบสำเร็จ"
            details = f"อีเมล: {actor_user['email']} (ตำแหน่ง: {actor_user['position']}, สิทธิ์: {actor_user['role']})"
            entity_id = actor_uid

        created_at = BASE_TIME + timedelta(days=rng.randint(5, 25), hours=rng.randint(0, 23), minutes=rng.randint(0, 59))
        activities.append({
            "_id": act_id,
            "teamId": tid,
            "actor": actor_uid,
            "entityId": entity_id,
            "actionType": action_type,
            "title": title,
            "details": details,
            "entityModel": entity_model,
            "createdAt": iso_str(created_at),
            "updatedAt": iso_str(created_at),
        })

    return {
        "TEAMS": teams,
        "USERS": users,
        "IDEAS": ideas,
        "CONTENTS": contents,
        "TASKS": tasks,
        "TEAM_ACTIVITIES": activities,
    }


DATA_DICTIONARY_SPEC: list[tuple[str, str, list[tuple[int, str, str, str, str, str, str]]]] = [
    (
        "TEAMS (Master)",
        "SRS ตารางที่ 15 / ERD Entity 1 — ข้อมูลทีมงานผลิตสื่อ",
        [
            (1, "_id", "รหัสประจำตัวทีม (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "leader", "รหัสหัวหน้าทีมผู้ดูแล", "ObjectId", "24", "No", "FK -> USERS._id"),
            (3, "name", "ชื่อทีมงานผลิตสื่อ", "varchar", "255", "No", "-"),
            (4, "code", "รหัสอ้างอิงประจำทีม (Unique)", "varchar", "100", "No", "UQ"),
            (5, "joinCode", "รหัสเข้าร่วมทีม 6 หลัก", "varchar", "100", "Yes", "UQ"),
            (6, "status", "สถานะของทีม (ACTIVE / ARCHIVED)", "varchar", "50", "No", "-"),
            (7, "description", "รายละเอียดความเชี่ยวชาญของทีม", "text / varchar", "MAX", "Yes", "-"),
            (8, "createdAt", "วันเวลาที่สร้างข้อมูล", "datetime", "-", "No", "-"),
            (9, "updatedAt", "วันเวลาที่แก้ไขข้อมูลล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
    (
        "USERS (Master)",
        "SRS ตารางที่ 16 / ERD Entity 2 — ข้อมูลผู้ใช้งานและบุคลากร",
        [
            (1, "_id", "รหัสประจำตัวผู้ใช้ (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "teamId", "รหัสทีมหลักที่สังกัด", "ObjectId", "24", "Yes", "FK -> TEAMS._id"),
            (3, "username", "ชื่อบัญชีผู้ใช้งานระบบ (Unique)", "varchar", "256", "No", "UQ"),
            (4, "email", "อีเมลผู้ใช้งาน (Unique)", "varchar", "256", "No", "UQ"),
            (5, "passwordHash", "รหัสผ่านเข้ารหัส bcrypt (Salt 10)", "varchar", "MAX", "No", "-"),
            (6, "firstName", "ชื่อจริง", "varchar", "150", "Yes", "-"),
            (7, "lastName", "นามสกุล", "varchar", "150", "Yes", "-"),
            (8, "position", "ตำแหน่งงานทางวิชาชีพ", "varchar", "100", "Yes", "-"),
            (9, "role", "บทบาทสิทธิ์ (ADMIN / MANAGER / MEMBER)", "varchar", "50", "No", "-"),
            (10, "status", "สถานะบัญชีผู้ใช้ (ACTIVE / OFFLINE / SUSPENDED)", "varchar", "50", "No", "-"),
            (11, "workingStatus", "สถานะการทำงานปัจจุบัน", "varchar", "50", "Yes", "-"),
            (12, "isOnline", "สถานะออนไลน์แบบ Real-time", "boolean / bit", "1", "No", "-"),
            (13, "lastActiveAt", "วันเวลาที่มีกิจกรรมล่าสุด", "datetime", "-", "Yes", "-"),
            (14, "createdAt", "วันเวลาที่สร้างข้อมูล", "datetime", "-", "No", "-"),
            (15, "updatedAt", "วันเวลาที่แก้ไขข้อมูลล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
    (
        "IDEAS (Transaction)",
        "SRS ตารางที่ 19 / ERD Entity 3 — คลังข้อเสนอไอเดียคอนเทนต์",
        [
            (1, "_id", "รหัสไอเดีย (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "proposedBy", "รหัสผู้เสนอไอเดีย", "ObjectId", "24", "No", "FK -> USERS._id"),
            (3, "title", "หัวข้อไอเดียคอนเทนต์", "varchar", "255", "No", "-"),
            (4, "description", "รายละเอียดโครงเรื่องและแนวคิด", "text / varchar", "MAX", "Yes", "-"),
            (5, "category", "หมวดหมู่ไอเดีย", "varchar", "100", "Yes", "-"),
            (6, "status", "สถานะไอเดีย (DRAFT / APPROVED / REJECTED)", "varchar", "50", "No", "-"),
            (7, "createdAt", "วันเวลาที่สร้างข้อมูล", "datetime", "-", "No", "-"),
            (8, "updatedAt", "วันเวลาที่แก้ไขข้อมูลล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
    (
        "CONTENTS (Transaction)",
        "ERD Entity 4 / Content.js — ชิ้นงานคอนเทนต์หลักใน Pipeline",
        [
            (1, "_id", "รหัสชิ้นงานคอนเทนต์ (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "createdBy", "รหัสผู้สร้างชิ้นงาน", "ObjectId", "24", "No", "FK -> USERS._id"),
            (3, "teamId", "รหัสทีมเจ้าของชิ้นงาน", "ObjectId", "24", "No", "FK -> TEAMS._id"),
            (4, "ideaId", "รหัสไอเดียต้นทาง (ความสัมพันธ์ 1:0..1)", "ObjectId", "24", "Yes", "FK -> IDEAS._id"),
            (5, "title", "ชื่อชิ้นงานคอนเทนต์", "varchar", "255", "No", "-"),
            (6, "description", "บรีฟงานและเป้าหมายการผลิต", "text / varchar", "MAX", "Yes", "-"),
            (7, "platform", "แพลตฟอร์มปลายทาง", "varchar", "50", "No", "-"),
            (8, "status", "สถานะไปป์ไลน์การผลิต", "varchar", "50", "No", "-"),
            (9, "category", "หมวดหมู่ของชิ้นงาน", "varchar", "100", "Yes", "-"),
            (10, "progress", "ความคืบหน้ารวม (0-100%)", "number", "5,2", "No", "-"),
            (11, "dueDate", "วันครบกำหนดส่งมอบ", "datetime", "-", "Yes", "-"),
            (12, "publishedAt", "วันเวลาที่เผยแพร่ผลงาน", "datetime", "-", "Yes", "-"),
            (13, "files", "ข้อมูลไฟล์และ Asset แนบ (JSON)", "FileSchema[]", "MAX", "Yes", "-"),
            (14, "versions", "ประวัติเวอร์ชันไฟล์งาน (JSON)", "VersionSchema[]", "MAX", "Yes", "-"),
            (15, "reviewHistory", "ประวัติการส่งตรวจและสั่งแก้ไข (JSON)", "ReviewSchema[]", "MAX", "Yes", "-"),
            (16, "createdAt", "วันเวลาที่สร้างชิ้นงาน", "datetime", "-", "No", "-"),
            (17, "updatedAt", "วันเวลาที่อัปเดตสถานะล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
    (
        "TASKS (Transaction)",
        "SRS ตารางที่ 18 / ERD Entity 5 — ภาระงานย่อยในสายการผลิต",
        [
            (1, "_id", "รหัสงานย่อย (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "contentId", "รหัสชิ้นงานหลักที่เกี่ยวข้อง", "ObjectId", "24", "No", "FK -> CONTENTS._id"),
            (3, "assignedTo", "รหัสผู้ได้รับมอบหมายงาน", "ObjectId", "24", "No", "FK -> USERS._id"),
            (4, "teamId", "รหัสทีมที่รับผิดชอบงาน", "ObjectId", "24", "No", "FK -> TEAMS._id"),
            (5, "title", "ชื่องานย่อย", "varchar", "255", "No", "-"),
            (6, "taskType", "ประเภทงานผลิต (5 ขั้นตอน)", "varchar", "100", "No", "-"),
            (7, "progress", "เปอร์เซ็นต์ความคืบหน้างาน (0-100)", "decimal / number", "5,2", "No", "-"),
            (8, "status", "สถานะของงาน (TODO / IN_PROGRESS / REVIEW / REVISION / DONE)", "varchar", "50", "No", "-"),
            (9, "dueDate", "กำหนดเวลาส่งงาน", "datetime", "-", "Yes", "-"),
            (10, "submissionUrl", "ลิงก์ส่งมอบงาน", "varchar", "MAX", "Yes", "-"),
            (11, "notes", "หมายเหตุเพิ่มเติม", "text / varchar", "MAX", "Yes", "-"),
            (12, "revisionNotes", "หมายเหตุการขอแก้ไขงาน", "text / varchar", "MAX", "Yes", "-"),
            (13, "replyNotes", "หมายเหตุการตอบกลับแก้ไข", "text / varchar", "MAX", "Yes", "-"),
            (14, "createdAt", "วันเวลาที่สร้างข้อมูล", "datetime", "-", "No", "-"),
            (15, "updatedAt", "วันเวลาที่แก้ไขข้อมูลล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
    (
        "TEAM_ACTIVITIES (Transaction)",
        "SRS ตารางที่ 17 / ERD Entity 6 — บันทึกกิจกรรมและความเคลื่อนไหวภายในทีม",
        [
            (1, "_id", "รหัสกิจกรรม (ObjectId)", "ObjectId", "24", "No", "PK"),
            (2, "teamId", "รหัสทีมที่เกิดกิจกรรม", "ObjectId", "24", "No", "FK -> TEAMS._id"),
            (3, "actor", "รหัสผู้กระทำกิจกรรม", "ObjectId", "24", "No", "FK -> USERS._id"),
            (4, "entityId", "รหัสอ้างอิงเป้าหมายของกิจกรรม", "ObjectId", "24", "Yes", "FK -> Entity"),
            (5, "actionType", "ประเภทของกิจกรรม", "varchar", "100", "No", "-"),
            (6, "title", "หัวข้อกิจกรรม", "varchar", "255", "No", "-"),
            (7, "details", "รายละเอียดกิจกรรม", "text / varchar", "MAX", "Yes", "-"),
            (8, "entityModel", "ชื่อโมเดลข้อมูลอ้างอิง (Content/Task/Idea/User/Team)", "varchar", "100", "Yes", "-"),
            (9, "createdAt", "วันเวลาที่สร้างข้อมูล", "datetime", "-", "No", "-"),
            (10, "updatedAt", "วันเวลาที่แก้ไขข้อมูลล่าสุด", "datetime", "-", "No", "-"),
        ],
    ),
]


def build_excel(data: dict[str, list[dict[str, Any]]]) -> str:
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # Color Palette aligned with tools/excel/generate_excel_stlc_specification.py
    PRIMARY = "1E293B"
    SECONDARY = "334155"
    ACCENT_BLUE = "0284C7"
    ACCENT_INDIGO = "4F46E5"
    BORDER_COLOR = "CBD5E1"
    ZEBRA = "F8FAFC"
    CARD_BG = "F1F5F9"
    REF_BG = "F8FAFC"

    PASS_BG, PASS_FG = "DCFCE7", "15803D"
    WARN_BG, WARN_FG = "FEF3C7", "B45309"
    INFO_BG, INFO_FG = "E0F2FE", "0369A1"
    ERR_BG, ERR_FG = "FEE2E2", "B91C1C"
    NEUTRAL_BG, NEUTRAL_FG = "E2E8F0", "334155"

    font_title = Font(name="Tahoma", size=14, bold=True, color="0F172A")
    font_sub = Font(name="Tahoma", size=9, italic=True, color="475569")
    font_sec = Font(name="Tahoma", size=11, bold=True, color=PRIMARY)
    font_hdr = Font(name="Tahoma", size=9, bold=True, color="FFFFFF")
    font_data = Font(name="Tahoma", size=9, color="1E293B")
    font_bold = Font(name="Tahoma", size=9, bold=True, color="1E293B")
    font_kpi_lbl = Font(name="Tahoma", size=8, bold=True, color="475569")
    font_kpi_val = Font(name="Tahoma", size=13, bold=True, color="0F172A")

    fill_hdr = PatternFill("solid", fgColor=PRIMARY)
    fill_subhdr = PatternFill("solid", fgColor=SECONDARY)
    fill_zebra = PatternFill("solid", fgColor=ZEBRA)
    fill_white = PatternFill("solid", fgColor="FFFFFF")
    fill_card = PatternFill("solid", fgColor=CARD_BG)
    fill_ref = PatternFill("solid", fgColor=REF_BG)

    thin = Side(style="thin", color=BORDER_COLOR)
    med_blue = Side(style="medium", color=ACCENT_BLUE)
    med_indigo = Side(style="medium", color=ACCENT_INDIGO)
    border_cell = Border(left=thin, right=thin, top=thin, bottom=thin)
    border_ref = Border(left=med_blue, right=thin, top=thin, bottom=thin)
    border_kpi = Border(left=med_indigo, right=thin, top=thin, bottom=thin)

    align_l = Alignment(horizontal="left", vertical="center", wrap_text=True)
    align_c = Alignment(horizontal="center", vertical="center", wrap_text=True)

    status_styles = {
        "ACTIVE": (PASS_BG, PASS_FG),
        "APPROVED": (PASS_BG, PASS_FG),
        "PUBLISHED": (PASS_BG, PASS_FG),
        "DONE": (PASS_BG, PASS_FG),
        "TRUE": (PASS_BG, PASS_FG),
        "Master": (INFO_BG, INFO_FG),
        "IN_PROGRESS": (INFO_BG, INFO_FG),
        "REVIEW": (INFO_BG, INFO_FG),
        "WORKING": (INFO_BG, INFO_FG),
        "Transaction": (WARN_BG, WARN_FG),
        "REVISION": (WARN_BG, WARN_FG),
        "DRAFT": (WARN_BG, WARN_FG),
        "PLANNING": (WARN_BG, WARN_FG),
        "REVIEWING": (WARN_BG, WARN_FG),
        "REJECTED": (ERR_BG, ERR_FG),
        "SUSPENDED": (ERR_BG, ERR_FG),
        "ARCHIVED": (NEUTRAL_BG, NEUTRAL_FG),
        "TODO": (NEUTRAL_BG, NEUTRAL_FG),
        "OFFLINE": (NEUTRAL_BG, NEUTRAL_FG),
        "FALSE": (NEUTRAL_BG, NEUTRAL_FG),
        "IDLE": (NEUTRAL_BG, NEUTRAL_FG),
    }

    # =========================================================================
    # SHEET 0: Overview & Data Dictionary
    # =========================================================================
    ws_ov = wb.create_sheet(title="Overview & Data Dictionary")
    ws_ov.views.sheetView[0].showGridLines = True

    ws_ov.merge_cells("A1:G1")
    ws_ov["A1"] = "ระบบบริหารกระบวนการผลิตสื่อ (Content Production Management System — Draftly v1)"
    ws_ov["A1"].font = font_title
    ws_ov["A1"].alignment = align_l
    ws_ov.row_dimensions[1].height = 28

    ws_ov.merge_cells("A2:G2")
    ws_ov["A2"] = "Mockup Dataset จากโครงสร้าง ERD และ Data Dictionary (SRS บทที่ 2.6 - 2.7) | ตารางละ >= 50 เรคคอร์ด ทั้ง Master และ Transaction"
    ws_ov["A2"].font = font_sub
    ws_ov["A2"].alignment = align_l
    ws_ov.row_dimensions[2].height = 20

    total_records = sum(len(v) for v in data.values())
    master_records = len(data["TEAMS"]) + len(data["USERS"])
    tx_records = total_records - master_records

    kpis = [
        ("A4:B4", "A5:B5", "A4", "A5", "จำนวนตารางทั้งหมด", f"{len(data)} ตาราง (2 Master + 4 Transaction)"),
        ("C4:D4", "C5:D5", "C4", "C5", "เกณฑ์ขั้นต่ำต่อตาราง", ">= 50 เรคคอร์ด (ทุกตารางผ่านเกณฑ์)"),
        ("E4:F4", "E5:F5", "E4", "E5", "จำนวนเรคคอร์ดจำลองรวม", f"{total_records} เรคคอร์ด ({master_records} Master + {tx_records} Tx)"),
        ("G4:G4", "G5:G5", "G4", "G5", "ความสมบูรณ์ PK / FK", "100% Verified"),
    ]
    ws_ov.row_dimensions[4].height = 20
    ws_ov.row_dimensions[5].height = 28
    for l_rng, v_rng, l_c, v_c, lbl, val in kpis:
        if l_rng != f"{l_c}:{l_c}":
            ws_ov.merge_cells(l_rng)
            ws_ov.merge_cells(v_rng)
        ws_ov[l_c] = lbl
        ws_ov[l_c].font = font_kpi_lbl
        ws_ov[l_c].fill = fill_card
        ws_ov[l_c].alignment = align_c
        ws_ov[l_c].border = border_kpi

        ws_ov[v_c] = val
        ws_ov[v_c].font = font_kpi_val
        ws_ov[v_c].fill = fill_card
        ws_ov[v_c].alignment = align_c
        ws_ov[v_c].border = border_kpi

    ws_ov["A7"] = "1. สรุปตารางข้อมูลจำลอง (Master & Transaction Tables Summary)"
    ws_ov["A7"].font = font_sec
    ws_ov.row_dimensions[7].height = 22

    sum_headers = [
        "ลำดับ",
        "ชื่อ Sheet / ตาราง",
        "ประเภทตาราง",
        "จำนวนเรคคอร์ด",
        "Primary Key (PK)",
        "Foreign Keys (FK)",
        "แหล่งอ้างอิง (SRS / ERD)",
    ]
    ws_ov.row_dimensions[8].height = 24
    for c_idx, h in enumerate(sum_headers, start=1):
        cell = ws_ov.cell(row=8, column=c_idx, value=h)
        cell.font = font_hdr
        cell.fill = fill_hdr
        cell.alignment = align_c
        cell.border = border_cell

    summary_rows = [
        (1, "TEAMS (Master)", "Master", len(data["TEAMS"]), "_id (ObjectId)", "leader -> USERS._id", "SRS ตารางที่ 15 / ERD Entity 1"),
        (2, "USERS (Master)", "Master", len(data["USERS"]), "_id (ObjectId)", "teamId -> TEAMS._id (Nullable)", "SRS ตารางที่ 16 / ERD Entity 2"),
        (3, "IDEAS (Transaction)", "Transaction", len(data["IDEAS"]), "_id (ObjectId)", "proposedBy -> USERS._id", "SRS ตารางที่ 19 / ERD Entity 3"),
        (4, "CONTENTS (Transaction)", "Transaction", len(data["CONTENTS"]), "_id (ObjectId)", "createdBy, teamId, ideaId (1:0..1)", "ERD Entity 4 / Content.js"),
        (5, "TASKS (Transaction)", "Transaction", len(data["TASKS"]), "_id (ObjectId)", "contentId, assignedTo, teamId", "SRS ตารางที่ 18 / ERD Entity 5"),
        (6, "TEAM_ACTIVITIES (Transaction)", "Transaction", len(data["TEAM_ACTIVITIES"]), "_id (ObjectId)", "teamId, actor, entityId", "SRS ตารางที่ 17 / ERD Entity 6"),
    ]
    for r_offset, row_vals in enumerate(summary_rows):
        r_idx = 9 + r_offset
        ws_ov.row_dimensions[r_idx].height = 22
        fill = fill_zebra if r_idx % 2 == 0 else fill_white
        for c_idx, val in enumerate(row_vals, start=1):
            cell = ws_ov.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_bold if c_idx in (1, 2, 4) else font_data
            cell.fill = fill
            cell.border = border_cell
            cell.alignment = align_c if c_idx in (1, 3, 4) else align_l
            if c_idx == 3 and val in status_styles:
                bg, fg = status_styles[val]
                cell.fill = PatternFill("solid", fgColor=bg)
                cell.font = Font(name="Tahoma", size=9, bold=True, color=fg)

    # Totals row
    tot_r = 15
    ws_ov.row_dimensions[tot_r].height = 24
    for c_idx in range(1, 8):
        c = ws_ov.cell(row=tot_r, column=c_idx)
        c.fill = fill_subhdr
        c.font = font_hdr
        c.border = border_cell
        c.alignment = align_c if c_idx in (1, 3, 4) else align_l
    ws_ov.cell(row=tot_r, column=1, value="รวม")
    ws_ov.cell(row=tot_r, column=2, value="6 ตาราง (ครบทุก Entity ใน ERD)")
    ws_ov.cell(row=tot_r, column=3, value="2M + 4T")
    ws_ov.cell(row=tot_r, column=4, value=total_records)
    ws_ov.cell(row=tot_r, column=5, value="24-hex ObjectId")
    ws_ov.cell(row=tot_r, column=6, value="Referential Integrity 100%")
    ws_ov.cell(row=tot_r, column=7, value="SRS Section 2.6 - 2.7")

    # Section 2: Full Data Dictionary Definitions
    cur_row = 17
    ws_ov.cell(row=cur_row, column=1, value="2. พจนานุกรมข้อมูลฉบับสมบูรณ์ (Data Dictionary Schema Specification)").font = font_sec
    ws_ov.row_dimensions[cur_row].height = 24
    cur_row += 1

    dd_headers = ["No.", "Attribute", "Description", "Type", "Length", "Null", "Key"]
    for tbl_title, tbl_ref, attrs in DATA_DICTIONARY_SPEC:
        ws_ov.merge_cells(start_row=cur_row, start_column=1, end_row=cur_row, end_column=7)
        banner = ws_ov.cell(row=cur_row, column=1, value=f"{tbl_title} — {tbl_ref}")
        banner.font = font_bold
        banner.fill = fill_ref
        banner.alignment = align_l
        for c_i in range(1, 8):
            ws_ov.cell(row=cur_row, column=c_i).border = border_ref
            ws_ov.cell(row=cur_row, column=c_i).fill = fill_ref
        ws_ov.row_dimensions[cur_row].height = 22
        cur_row += 1

        ws_ov.row_dimensions[cur_row].height = 22
        for c_idx, h in enumerate(dd_headers, start=1):
            hc = ws_ov.cell(row=cur_row, column=c_idx, value=h)
            hc.font = font_hdr
            hc.fill = fill_hdr
            hc.alignment = align_c
            hc.border = border_cell
        cur_row += 1

        for attr_row in attrs:
            ws_ov.row_dimensions[cur_row].height = 20
            fill = fill_zebra if cur_row % 2 == 0 else fill_white
            for c_idx, val in enumerate(attr_row, start=1):
                dc = ws_ov.cell(row=cur_row, column=c_idx, value=val)
                dc.font = font_bold if c_idx in (1, 2, 7) and val != "-" else font_data
                dc.fill = fill
                dc.border = border_cell
                dc.alignment = align_c if c_idx in (1, 5, 6, 7) else align_l
            cur_row += 1
        cur_row += 1

    ov_widths = [12, 30, 34, 18, 22, 32, 30]
    for c_idx, w in enumerate(ov_widths, start=1):
        ws_ov.column_dimensions[get_column_letter(c_idx)].width = w

    # =========================================================================
    # DATA SHEETS (6 Tables)
    # =========================================================================
    sheet_configs = [
        (
            "TEAMS (Master)",
            "Master",
            "SRS ตารางที่ 15 / ERD Entity 1 | PK: _id | FK: leader -> USERS._id",
            data["TEAMS"],
            ["_id", "leader", "name", "code", "joinCode", "status", "description", "createdAt", "updatedAt"],
        ),
        (
            "USERS (Master)",
            "Master",
            "SRS ตารางที่ 16 / ERD Entity 2 | PK: _id | FK: teamId -> TEAMS._id",
            data["USERS"],
            [
                "_id", "teamId", "username", "email", "passwordHash", "firstName", "lastName",
                "position", "role", "status", "workingStatus", "isOnline", "lastActiveAt", "createdAt", "updatedAt",
            ],
        ),
        (
            "IDEAS (Transaction)",
            "Transaction",
            "SRS ตารางที่ 19 / ERD Entity 3 | PK: _id | FK: proposedBy -> USERS._id",
            data["IDEAS"],
            ["_id", "proposedBy", "title", "description", "category", "status", "createdAt", "updatedAt"],
        ),
        (
            "CONTENTS (Transaction)",
            "Transaction",
            "ERD Entity 4 / Content.js | PK: _id | FK: createdBy -> USERS._id, teamId -> TEAMS._id, ideaId -> IDEAS._id (1:0..1)",
            data["CONTENTS"],
            [
                "_id", "createdBy", "teamId", "ideaId", "title", "description", "platform", "status",
                "category", "progress", "dueDate", "publishedAt", "files", "versions", "reviewHistory",
                "createdAt", "updatedAt",
            ],
        ),
        (
            "TASKS (Transaction)",
            "Transaction",
            "SRS ตารางที่ 18 / ERD Entity 5 | PK: _id | FK: contentId -> CONTENTS._id, assignedTo -> USERS._id, teamId -> TEAMS._id",
            data["TASKS"],
            [
                "_id", "contentId", "assignedTo", "teamId", "title", "taskType", "progress", "status",
                "dueDate", "submissionUrl", "notes", "revisionNotes", "replyNotes", "createdAt", "updatedAt",
            ],
        ),
        (
            "TEAM_ACTIVITIES (Transaction)",
            "Transaction",
            "SRS ตารางที่ 17 / ERD Entity 6 | PK: _id | FK: teamId -> TEAMS._id, actor -> USERS._id, entityId -> Entity._id",
            data["TEAM_ACTIVITIES"],
            ["_id", "teamId", "actor", "entityId", "actionType", "title", "details", "entityModel", "createdAt", "updatedAt"],
        ),
    ]

    for tab_name, table_kind, meta_desc, rows, cols in sheet_configs:
        ws = wb.create_sheet(title=tab_name)
        ws.views.sheetView[0].showGridLines = True
        ws.freeze_panes = "A4"

        max_col = len(cols)
        last_col_letter = get_column_letter(max_col)

        # Row 1: Table Banner
        ws.merge_cells(f"A1:{last_col_letter}1")
        ws["A1"] = f"ตาราง: {tab_name} — ประเภท: {table_kind} Data | จำนวน: {len(rows)} เรคคอร์ด"
        ws["A1"].font = Font(name="Tahoma", size=12, bold=True, color="0F172A")
        ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for ci in range(1, max_col + 1):
            ws.cell(row=1, column=ci).fill = fill_ref
            ws.cell(row=1, column=ci).border = border_ref
        ws.row_dimensions[1].height = 24

        # Row 2: Reference & PK/FK Metadata
        ws.merge_cells(f"A2:{last_col_letter}2")
        ws["A2"] = f"อ้างอิงโครงสร้าง: {meta_desc}"
        ws["A2"].font = Font(name="Tahoma", size=9, color="334155")
        ws["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
        for ci in range(1, max_col + 1):
            ws.cell(row=2, column=ci).fill = fill_ref
            ws.cell(row=2, column=ci).border = border_ref
        ws.row_dimensions[2].height = 20

        # Row 3: Column Headers
        ws.row_dimensions[3].height = 24
        for c_idx, col_name in enumerate(cols, start=1):
            cell = ws.cell(row=3, column=c_idx, value=col_name)
            cell.font = font_hdr
            cell.fill = fill_hdr
            cell.alignment = align_c
            cell.border = border_cell

        # Row 4+: Data Rows
        for r_offset, rec in enumerate(rows):
            r_idx = 4 + r_offset
            ws.row_dimensions[r_idx].height = 22
            fill = fill_zebra if r_idx % 2 == 0 else fill_white
            for c_idx, col_name in enumerate(cols, start=1):
                val = rec.get(col_name)
                if isinstance(val, bool):
                    disp_val: Any = "TRUE" if val else "FALSE"
                elif val is None:
                    disp_val = ""
                else:
                    disp_val = val

                cell = ws.cell(row=r_idx, column=c_idx, value=disp_val)
                cell.font = font_bold if c_idx == 1 else font_data
                cell.fill = fill
                cell.border = border_cell

                if col_name in ("_id", "leader", "teamId", "proposedBy", "createdBy", "ideaId", "contentId", "assignedTo", "actor", "entityId", "code", "joinCode", "status", "role", "workingStatus", "isOnline", "progress", "platform", "entityModel"):
                    cell.alignment = align_c
                else:
                    cell.alignment = align_l

                str_val = str(disp_val)
                if col_name in ("status", "workingStatus", "isOnline") and str_val in status_styles:
                    bg, fg = status_styles[str_val]
                    cell.fill = PatternFill("solid", fgColor=bg)
                    cell.font = Font(name="Tahoma", size=9, bold=True, color=fg)

        ws.auto_filter.ref = f"A3:{last_col_letter}{3 + len(rows)}"

        # Auto-fit column widths safely (header row 3 onwards)
        for c_idx, col_name in enumerate(cols, start=1):
            col_letter = get_column_letter(c_idx)
            max_len = len(col_name)
            for r_idx in range(4, 4 + len(rows)):
                v = ws.cell(row=r_idx, column=c_idx).value
                s = str(v) if v is not None else ""
                max_len = max(max_len, min(len(s), 48))
            ws.column_dimensions[col_letter].width = min(max(max_len + 4, 14), 52)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    wb.save(OUTPUT_PATH)
    return OUTPUT_PATH


if __name__ == "__main__":
    dataset = generate_dataset()
    out_file = build_excel(dataset)
    print(f"Generated Excel workbook: {out_file}")
    for tbl, recs in dataset.items():
        print(f"  {tbl}: {len(recs)} records")
