def calculate_grade(marks):
    """Return grade and encouraging message based on marks."""
    if 90 <= marks <= 100:
        return "A", "Outstanding work! Keep shining "
    elif 80 <= marks <= 89:
        return "B", "Great job! You're doing really well "
    elif 70 <= marks <= 79:
        return "C", "Good effort! Keep pushing forward "
    elif 60 <= marks <= 69:
        return "D", "You passed, but you can aim higher "
    else:
        return "F", "Don't give up! Learn from mistakes and try again " 
# Main Program
print("Student Grade Calculator ")
name = input("Enter student name: ")
while True:
    try:
        marks = int(input("Enter marks (0-100): "))
        if 0 <= marks <= 100:
            grade, message = calculate_grade(marks)
            print(f"RESULT FOR {name}:")
            print(f"Marks:{marks}/100")
            print(f"your grade is {grade}.")
            print(message)
            break
        else:
            print("Invalid input. Marks must be between 0 and 100.")
    except ValueError:
        print(" Please enter a valid number.")