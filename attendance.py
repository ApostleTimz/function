"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.

#import datetime

#attendance = {}

def register_student(student_id, name):
# Register a student in the system.
"""
"""
def mark_present(student_ids):
 #   Mark multiple students as present for today.
    today = str(datetime.date.today())
    # implement logic
    pass

def mark_absent(student_ids):
  Mark multiple students as absent for today.
    today = str(datetime.date.today())
    #implement logic
    pass

def get_report(**kwargs):
   Generate attendance report with optional filters.
    report = {}
    # implement logic

    return report
"""


attendance = {
    "101": {"name": "Alice", "present_days": [], "absent_days": []},
    "102": {"name": "Bob", "present_days": [], "absent_days": []},
    "103": {"name": "Charlie", "present_days": [], "absent_days": []},
}

def mark_attendance(date, present_ids, absent_ids):
    for sid in present_ids:
        if sid in attendance:
            attendance[sid]["present_days"].append(date)
    for sid in absent_ids:
        if sid in attendance:
            attendance[sid]["absent_days"].append(date)

def check_history(student_id):
    return attendance.get(student_id, "Not found")

def generate_report(**kwargs):
    report = {}
    for sid, record in attendance.items():
        total_present = len(record["present_days"])
        total_absent = len(record["absent_days"])
        if kwargs.get("only_present") and total_present == 0:
            continue
        if kwargs.get("only_absent") and total_absent == 0:
            continue
        report[sid] = {
            "name": record["name"],
            "present": total_present,
            "absent": total_absent
        }
    return report

while True:
    choice = input("1. Mark Attendance  2. Check History  3. Report  4. Exit: ")
    if choice == "1":
        date = input("Enter date (YYYY-MM-DD): ")
        present_ids = []
        absent_ids = []
        n = int(input("How many present students? "))
        for _ in range(n):
            sid = input("Enter present student ID: ")
            present_ids.append(sid)
        m = int(input("How many absent students? "))
        for _ in range(m):
            sid = input("Enter absent student ID: ")
            absent_ids.append(sid)
        mark_attendance(date, present_ids, absent_ids)
        print("Attendance marked.")
    elif choice == "2":
        sid = input("Enter student ID: ")
        print(check_history(sid))
    elif choice == "3":
        opt = input("Report type (all/present/absent): ")
        if opt == "present":
            print(generate_report(only_present=True))
        elif opt == "absent":
            print(generate_report(only_absent=True))
        else:
            print(generate_report())
    elif choice == "4":
        break
    else:
        print("Invalid choice")
