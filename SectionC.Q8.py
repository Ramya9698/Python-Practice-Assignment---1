# Q8. Smart Grade & Category System

marks = int(input("Enter marks (0-100): "))

# Validation
if marks < 0 or marks > 100:
    print("Invalid marks")
else:
    # Grade determination
    if marks >= 90:
        grade = "A"
        category = "Distinction"
        message = "Outstanding! Keep it up!"
    elif marks >= 75:
        grade = "B"
        category = "Merit"
        message = "Great job! You're doing really well."
    elif marks >= 60:
        grade = "C"
        category = "Pass"
        message = "Good effort! Keep improving."
    elif marks >= 45:
        grade = "D"
        category = "Pass"
        message = "You passed! Work harder next time."
    else:
        grade = "F"
        category = "Fail"
        message = "Don't give up! Practice more."

    # Output
    print(f"Grade: {grade}")
    print(f"Category: {category}")
    print(f"Message: {message}")