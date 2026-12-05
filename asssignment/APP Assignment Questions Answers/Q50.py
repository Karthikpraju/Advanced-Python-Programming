# Question 50: Remove Elements Greater Than 20 Using Decorator and Filter
# Question
# Given a list of integers [5, 10, 23, 40, 8], write a Python program to remove all elements whose
# values are greater than 20 and return the filtered list. Implement the solution using a decorator function
# and Python's built-in filter() function.
# Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 1000, must use both a decorator
# function and filter().
# Input: nums = [5, 10, 23, 40, 8] →
# Output: [5, 10, 8]

def filter_decorator(func):
    def wrapper(nums):
        print("Original List:", nums)
        filtered = func(nums)
        print("Filtered List (<= 20):", filtered)
        return filtered
    return wrapper

@filter_decorator
def remove_greater_than_20(nums):
    return list(filter(lambda x: x <= 20, nums))

nums = [5, 10, 23, 40, 8]
remove_greater_than_20(nums)
