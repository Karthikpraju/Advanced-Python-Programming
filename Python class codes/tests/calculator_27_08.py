import math
import pytest


def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b


def normal_division(a, b):
    if b == 0:
        raise ZeroDivisionError("Denominator cannot be zero!")
    else:
        return a / b

def floor_divison(a, b):
    if b == 0:
        return -1
    else:
        return a // b
   
def modulus_division(a, b):
    if b == 0:
        return -1
    else:
        return a % b
    
def power(a, b):
    return math.pow(a, b)

def square_root(a):
    if a < 0:
        return -1
    else:
        math.sqrt(a)