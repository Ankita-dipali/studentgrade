#  Student Grade Calculator

A simple Python program that calculates a student's grade based on their marks and provides an encouraging message.  
This project demonstrates basic Python concepts such as functions, conditionals, loops, error handling, and user input.

---

# Features
- Accepts student name and marks (0–100).
- Returns grade (`A`–`F`) with a motivational message.
- Handles invalid inputs (negative numbers, numbers above 100, non-numeric input).
- Allows multiple students to be processed in one run.
- Provides clear, user-friendly output.

---

# How It Works
1. The program asks for the student’s name.
2. It then prompts for marks between 0 and 100.
3. Based on the marks, the program assigns a grade:
   - **A**: 90–100 → *Outstanding work! Keep shining.*
   - **B**: 80–89 → *Great job! You're doing really well.*
   - **C**: 70–79 → *Good effort! Keep pushing forward.*
   - **D**: 60–69 → *You passed, but you can aim higher.*
   - **F**: Below 60 → *Don't give up! Learn from mistakes and try again.*
4. If invalid input is given, the program shows an error message and asks again.

---

# Running the Program
Make sure you have Python installed (version 3.6+ recommended).

```bash
python grade_calculator.py

=== Student Grade Calculator ===
Enter student name (or 'exit' to quit): Alice
Enter marks (0-100): 95

RESULT FOR Alice:
Marks: 95/100
Grade: A
Outstanding work! Keep shining.
Input:

Name: Bob
Marks: 85

Expected Output:
RESULT FOR Bob:
Marks: 85/100
Grade: B
Great job! You're doing really well.