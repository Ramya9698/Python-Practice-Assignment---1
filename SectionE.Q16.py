# Q16. Dictionary — Student Management System

students = {"rahul": 90, "john": 55, "anita": 72, "priya": 38, "sara": 85}

# 1. Print all student names (keys only)
print("Student names:", students.keys())

# 2. Print all marks (values only)
print("Marks:", students.values())

# 3. Print all name-mark pairs using .items()
print("Name-Mark pairs:", students.items())

# 4. Add a new student: 'ram' with marks 67
students["ram"] = 67
print("After adding ram:", students)

# 5. Update john's marks to 78 (he improved!)
students["john"] = 78
print("After updating john:", students)

# 6. Remove 'priya' from the dictionary
students.pop("priya")
print("After removing priya:", students)

# 7. Safe lookup: get marks for 'meera' (not in dict)
print("Meera's marks:", students.get("meera", "Not enrolled"))

# 8. Find and print the student with the HIGHEST marks (manual loop)
top_student = ""
top_marks = 0
for name, mark in students.items():
    if mark > top_marks:
        top_marks = mark
        top_student = name
print("Top student:", top_student, "with marks", top_marks)

# 9. Count how many students scored above 70
count = 0
for mark in students.values():
    if mark > 70:
        count += 1
print("Students scoring above 70:", count)

# 10. Print a grade report: name → mark → grade
# Grade system: A(90+), B(75-89), C(60-74), D(45-59), F(<45)
for name, mark in students.items():
    if mark >= 90:
        grade = "A"
    elif mark >= 75:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    elif mark >= 45:
        grade = "D"
    else:
        grade = "F"
    print(f"{name} → {mark} → {grade}")