# Question 29: Happy Number
# Question
# Write a program to determine if a number n is happy. A happy number is defined by replacing the
# number by the sum of the squares of its digits repeatedly until it equals 1, or loops endlessly in a cycle.
# Return true if n is a happy number, and false if not.
# Constraints: 1 <= n <= 2³¹ - 1
# Example 1: n = 19 → true
# Example 2: n = 2 → false

def isHappy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1

print(isHappy(19)) # True
print(isHappy(2)) # False
