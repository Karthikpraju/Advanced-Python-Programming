def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        print("Division is not allowed here!!")
        return -1
    else:
        return a / b

def modulus(a, b):
    return a % b

def floor_division(a, b):
    return a // b
