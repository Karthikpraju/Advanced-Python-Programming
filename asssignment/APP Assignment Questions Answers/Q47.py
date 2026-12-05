# Question 47: Sum of Odd Numbers in a List
# Question
# You are given a list of integers containing both odd and even numbers. Calculate the sum of all odd
# numbers present in the list using the following approaches:
#   1. Using a regular function parameter.
#   2. Using list comprehension.
#   3. Using a user-defined function.
# Constraints: 1 <= nums.length <= 100, -1000 <= nums[i] <= 1000
# Example 1: [1, 2, 3, 4, 5, 6] → 9
# Example 2: [10, 15, 20, 25, 30, 35] → 75
# Example 3: [2, 4, 6, 8] → 0

# 1. Using a regular function parameter (with loop)
def sum_odd_regular(nums):
    total = 0
    for x in nums:
        if x % 2 != 0:
            total += x
    return total

# 2. Using list comprehension
def sum_odd_comprehension(nums):
    return sum([x for x in nums if x % 2 != 0])

# 3. Using a user-defined helper function
def is_odd(n):
    return n % 2 != 0

def sum_odd_udf(nums):
    return sum(filter(is_odd, nums))

data = [1, 2, 3, 4, 5, 6]
print("Regular Function:", sum_odd_regular(data))
print("List Comprehension:", sum_odd_comprehension(data))
print("User-Defined Function:", sum_odd_udf(data))
