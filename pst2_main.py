# pst2_main fragment 2.2

import json

DATA_FILE = "msms.json"
app_data = {}

def load_data():
    global app_data
    try:
        with open(DATA_FILE, "r") as f:
            app_data = json.load(f)
    except FileNotFoundError:
        app_data = {
            "students": [],
            "teachers": [],
            "attendance": [],
            "next_student_id": 1,
            "next_teacher_id": 1
        }

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(app_data, f, indent=4)

def add_teacher(**fields):
    """Create a new teacher with an auto-incremented id."""
    tid = app_data["next_teacher_id"]
    teacher = {"id": tid, **fields}
    app_data["teachers"].append(teacher)
    app_data["next_teacher_id"] += 1
    return teacher

def update_teacher(teacher_id, **fields):
    """Update an existing teacher by id. Returns True if updated, False if not found."""
    for t in app_data["teachers"]:
        if t.get("id") == teacher_id:
            for k, v in fields.items():
                t[k] = v
            return True
    return False

def remove_teacher(teacher_id):
    """Remove a teacher by id. Returns True if removed, False if not found."""
    for i, t in enumerate(app_data["teachers"]):
        if t.get("id") == teacher_id:
            app_data["teachers"].pop(i)
            return True
    return False

def update_student(student_id, **fields):
    """Update an existing student by id. Returns True if updated, False if not found."""
    for s in app_data["students"]:
        if s.get("id") == student_id:
            for k, v in fields.items():
                s[k] = v
            return True
    return False

def remove_student(student_id):
    """Remove a student by id. Returns True if removed, False if not found."""
    for i, s in enumerate(app_data["students"]):
        if s.get("id") == student_id:
            app_data["students"].pop(i)
            return True
    return False
