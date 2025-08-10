# Ojas- 
# Music School Management System (MSMS) - PST1

## Overview
This project is the **PST1: In-Memory Prototype** of the Music School Management System (MSMS) for FIT1056 – Introduction to Software Engineering.

It demonstrates:
- Basic **classes** for students and teachers
- **In-memory lists** as temporary databases
- **Helper functions** for data manipulation
- **Front desk functions** for high-level operations
- **Interactive main menu** for a receptionist user

All data is stored **in memory only** and will be lost when the program stops.

---

## File
- `MSMS.py` – Single-file version containing all PST1 functionality.

---

## How to Run

1. Download `MSMS.py`
2. Open a terminal in the folder containing `MSMS.py`
3. Run:
   ```bash
   python MSMS.py
   ```

---

## Usage Instructions
When you run `MSMS.py`, you will see a menu:

```
===== Music School Front Desk =====
1. Register New Student
2. Enrol Existing Student
3. Lookup Student or Teacher
4. List all Students
5. List all Teachers
q. Quit
```

### Example Workflow
1. Choose **1** to register a new student:
   - Enter student name: `John Smith`
   - Enter instrument: `Piano`
2. Choose **4** to list all students.
3. Choose **5** to list all teachers (if any have been added).
4. Choose **3** to search for a name or speciality.

---

## Git Commit Suggestions
Follow the convention:
- **Part 0**: `chore: initial project setup with Git`
- **Fragment 1.1**: `feat: add Student and Teacher classes with in-memory storage`
- **Fragment 1.2**: `feat: implement core helper functions`
- **Fragment 1.3**: `feat: implement front desk functions`
- **Fragment 1.4**: `feat: implement main menu loop`

---

## Author
Ojas Srivastava   – FIT1056 – Semester 2, 2025
