'''
def outer():
    message="hello MCA students"
    def inner():
        print(message)
    return inner

greet=outer()
greet()
print("Inspect closure",greet)
print("Inspect using __closure__",greet.__closure__)
print("cell connect",greet.__closure__[0].cell_contents)

'''

'''
def process_marks(marks):
    def is_valid(mark):
        return 0 <= mark <= 100
    for mark in marks:
        if is_valid(mark):
            print(mark)
        
process_marks([89,45,90,100])

'''


'''
#lexical scope
college="Amrita University"#gobal scope

def create_result(student_name):#student_name is free variable
    course="MCA"#enclosing scope
    
    def display_result(marks):# marks is local parameters
        result="Pass" if marks >= 40 else "Fail"
        print("Student:",student_name)# student_name
        print("Course:",course)#print() built-in
        print("college:",college)#result is local scope
        print("result:",result)#not local or 
        print("Python:",python_version)
    return display_result

python_version="Python 3.13"
result=create_result("Shantha")
result(85)

'''
'''
def create_grade_calculator(pass_marks):
    def calculate(marks):
        if marks >= pass_marks:
            return "Pass"
        else:
            return "Fail"
    return calculate
result_checker=create_grade_calculator(40)
ug_checker=create_grade_calculator(40)
pg_checker=create_grade_calculator(50)

print("raju:",result_checker(45))
print("Smitha:",pg_checker(85))
'''

'''
#nonlocal scope
def create_account(initial_balance):
    balance=initial_balance
    def deposit(amount):
        nonlocal balance
        balance= balance+amount
        return balance
    return deposit
account=create_account(5000)

print(account(1000))
print(account(500))
'''
