# Q19. Student Report Card Generator

# 1. DICTIONARY — 5+ students, each with maths/science/english marks
# students = {"Rahul":{"maths":88,"science":75,"english":92}, ...}
# 1. Dictionary of students with marks
students = {
    "Rahul": {"maths": 88, "science": 75, "english": 92},
    "John": {"maths": 55, "science": 68, "english": 72},
    "Anita": {"maths": 91, "science": 89, "english": 95},
    "Priya": {"maths": 42, "science": 50, "english": 38},
    "Sara": {"maths": 77, "science": 85, "english": 80},
    "Ram": {"maths": 67, "science": 70, "english": 65}
}


# 2. def calculate_average(marks_dict) ® returns average of 3 subjects
# 2. Function to calculate average
def calculate_average(marks_dict):
    total = sum(marks_dict.values())
    return total / len(marks_dict)


# 3. def get_grade(average) ® returns A/B/C/D/F
# 3. Function to get grade
def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 45:
        return "D"
    else:
        return "F"


# 4. def get_remark(grade) ® returns motivational message
# 4. Function to get motivational remark
def get_remark(grade):
    if grade == "A":
        return "Outstanding! Keep it up!"
    elif grade == "B":
        return "Great job! You're doing really well."
    elif grade == "C":
        return "Good effort! Keep improving."
    elif grade == "D":
        return "You passed! Work harder next time."
    else:
        return "Don't give up! Practice more."


# 5. for name, subjects in students.items():
# --- Report Generation ---
averages = []
grades_set = set()

print("=== Student Report Card ===\n")

for name, subjects in students.items():
    avg = calculate_average(subjects)
    grade = get_grade(avg)
    remark = get_remark(grade)

    averages.append(avg)
    grades_set.add(grade)

    print(f"Name: {name}")
    print(f"Marks: {subjects}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-" * 30)


# 6. Collect all averages in a list ® find class avg, highest, lowest
# 6. Class statistics
class_avg = sum(averages) / len(averages)
highest = max(averages)
lowest = min(averages)

print("\n=== Class Statistics ===")
print(f"Class Average: {class_avg:.2f}")
print(f"Highest Average: {highest:.2f}")
print(f"Lowest Average: {lowest:.2f}")



# 7. Collect all grades in a SET ® print unique grades awarded
# 7. Unique grades awarded
print("Unique Grades:", grades_set)