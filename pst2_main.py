# pst2_main fragment 2.4

import json
import datetime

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


def check_in(student_id, course_id, timestamp=None):
    """Records a student's attendance for a course."""
    if timestamp is None:
        timestamp = datetime.datetime.now().isoformat()
    
    check_in_record = {
        "student_id": student_id,
        "course_id": course_id,
        "timestamp": timestamp
    }
    app_data['attendance'].append(check_in_record)
    print(f"Receptionist: Student {student_id} checked into {course_id}.")

def print_student_card(student_id):
    """Creates a text file badge for a student."""
    student_to_print = None
    for s in app_data['students']:
        if s['id'] == student_id:
            student_to_print = s
            break
    
    if student_to_print:
        filename = f"{student_id}_card.txt"
        with open(filename, 'w') as f:
            f.write("========================\n")
            f.write(f"  MUSIC SCHOOL ID BADGE\n")
            f.write("========================\n")
            f.write(f"ID: {student_to_print['id']}\n")
            f.write(f"Name: {student_to_print['name']}\n")
            f.write(f"Enrolled In: {', '.join(student_to_print.get('enrolled_in', []))}\n")
        print(f"Printed student card to {filename}.")
    else:
        print(f"Error: Could not print card, student {student_id} not found.")

def main():
    load_data()

    while True:
        print("\n===== MSMS v2 (Persistent) =====")
        print("1. Check-in Student")
        print("2. Print Student Card")
        print("3. Update Teacher Info")
        print("4. Remove Student")
        print("q. Quit and Save")
        
        choice = input("Enter your choice: ")
        
        made_change = False
        if choice == '1':
            student_id = int(input("Enter student ID: "))
            course_id = input("Enter course ID: ")
            check_in(student_id, course_id)
            made_change = True

        elif choice == '2':
            student_id = int(input("Enter student ID: "))
            print_student_card(student_id)

        elif choice == '3':
            teacher_id = int(input("Enter teacher ID: "))
            field = input("Enter field to update (e.g., name, speciality): ")
            value = input(f"Enter new value for {field}: ")
            update_teacher(teacher_id, **{field: value})
            made_change = True

        elif choice == '4':
            student_id = int(input("Enter student ID to remove: "))
            remove_student(student_id)
            made_change = True

        elif choice.lower() == 'q':
            print("Saving final changes and exiting.")
            break
        else:
            print("Invalid choice.")
            
        if made_change:
            save_data()

    save_data()

if __name__ == "__main__":
    main()
