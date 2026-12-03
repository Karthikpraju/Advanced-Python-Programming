from University_27_08.student_27_08 import student_details
from University_27_08.result_27_08 import calculate_percentage
# here we are just importing a specific function from a sub-module from the main-module

student_details("Anita", "MCA")
marks = [89,78,90,82,79,70]
percentage = calculate_percentage(marks)
print(f"Percentage: {percentage: .2f}%")