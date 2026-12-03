from Student_details_27_08.student_result_27_08 import calculate_total
from Student_details_27_08.student_result_27_08 import calculate_percentage
from Student_details_27_08.student_result_27_08 import calculate_grade

n = int(input("Enter the number of subjects: "))

marks = []
for i in range(n):
    mark = float(input(f"Enter the marks for the subject {i + 1}: "))
    marks.append(mark)
    
