# Question 48: Palindrome Number Using a Decorator Function
# Question
# A decorator is a function that takes another function as an argument and extends its functionality
# without modifying its original code. Write a Python program to check whether a given integer num is a
# palindrome number using a decorator function.
# Constraints: 0 <= num <= 10⁹ , non-negative integer. Example 1: num = 121 → 121 is a
# Palindrome Example 2: num = 1234 → 1234 is Not a Palindrome

def palindrome_decorator(func):
    def wrapper(num):
        if num < 0:
            print("Input must be a non-negative integer.")
            return
        result = func(num)
        if result:
            print(f"{num} is a Palindrome")
        else:
            print(f"{num} is Not a Palindrome")
    return wrapper

@palindrome_decorator
def is_palindrome(num):
    s = str(num)
    return s == s[::-1]

is_palindrome(121)
is_palindrome(1234)
