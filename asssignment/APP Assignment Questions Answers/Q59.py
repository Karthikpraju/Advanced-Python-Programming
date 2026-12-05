# Question 59: Student Marks Management System
# Question
# A university examination department wants to develop a Student Marks Management System to store
# student marks electronically. The examination staff should be able to enter the student's name and
# marks. Since the data is entered manually, the system must handle possible errors and invalid inputs.
# The system should follow these rules:
#   1. The student's name cannot be empty. Use an assert statement to validate the name.
#   2. The marks must be numeric. If the user enters a character or string such as ABC, the program
#      should handle the ValueError.
#   3. Marks must be between 0 and 100.
#   4. Create a user-defined exception called InvalidMarksError.
#   5. If the marks are less than 0 or greater than 100, raise InvalidMarksError.
#   6. Valid student records should be stored in a file named student_records.txt.
#   7. The program should use try, except, and finally blocks to handle exceptions and ensure that
#      the record-processing operation is completed.
#   8. The user should be allowed to enter details for multiple students using a loop.
#   9. After processing each student, ask whether the user wants to enter another record.

class InvalidMarksError(Exception):
    pass

def student_marks_system():
    while True:
        try:
             name = input("Enter student name: ").strip()
             assert name != "", "Student name cannot be empty!"

                marks = float(input("Enter marks (0-100): "))
                if marks < 0 or marks > 100:
                    raise InvalidMarksError("Marks must be between 0 and 100.")

                with open("student_records.txt", "a") as f:
                    f.write(f"Name: {name}, Marks: {marks}\n")
                print(f"Record saved for {name}.")







             except AssertionError as e:
                 print("Assertion Error:", e)
             except ValueError:
                 print("Value Error: Marks must be numeric.")
             except InvalidMarksError as e:
                 print("Invalid Marks Error:", e)
             finally:
                 print("Record processing completed.")

        again = input("Do you want to enter another record? (yes/no):
").strip().lower()
        if again != "yes":
            break

student_marks_system()
