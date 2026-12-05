# Question 57: Student Performance Analyzer
# Question
# Use multiple standard-library modules to build a small student performance analyzer. Given student
# marks: students = {"Tarun": [82, 91, 78], "Karthik": [65, 72, 68],
# "Chadrika": [91, 95, 89], "Trisha": [76, 81, 79], "Atul": [88, 84, 92]} The
# program should:
#    Calculate each student's average.
#    Find the highest average.
#    Randomly select one student.
#    Display the current date.
#    Use Counter to classify grades.
#    Use reduce() to calculate total marks.

import statistics
import random
import datetime
from collections import Counter
from functools import reduce







students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

print("Report Date:", datetime.date.today().strftime("%d-%m-%Y"))

averages = {}
grades = []

for name, marks in students.items():
    total = reduce(lambda a, b: a + b, marks)
    avg = statistics.mean(marks)
    averages[name] = avg

     if avg >= 90:
         grade = "A+"
     elif avg >= 80:
         grade = "A"
     elif avg >= 70:
         grade = "B"
     else:
         grade = "C"
     grades.append(grade)
     print(f"{name}: Total = {total}, Average = {avg:.2f}, Grade = {grade}")

top_student = max(averages, key=averages.get)
print(f"\nHighest Average: {top_student} ({averages[top_student]:.2f})")
print("Randomly Selected Student:", random.choice(list(students.keys())))
print("Grade Distribution:", dict(Counter(grades)))
