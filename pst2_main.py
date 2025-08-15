# pst2_main.py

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
