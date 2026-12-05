# Question 49: Cumulative Average Using a Closure Function in Python
# Question
# Write a Python program to calculate the cumulative average of numbers entered by the user one by one
# using a closure function. The program should:
#   1. Define an outer function that initializes an empty list.
#   2. Define an inner function that accepts a number as an argument.
#   3. Use the append() function to add each entered number to the list.
#   4. Calculate and display the cumulative average after every insertion.
#   5. Use the closure concept to retain the list and its values between function calls.
# Constraints: 1 <= n <= 100, -1000 <= num <= 1000
# Example 1: n = 4, inputs 10, 20, 30, 40 → 10.0, 15.0, 20.0, 25.0

def cumulative_average_maker():
    numbers = []

     def add_number(num):
         numbers.append(num)
         avg = sum(numbers) / len(numbers)
         print(f"Cumulative Average: {avg}")
         return avg

     return add_number

# Example execution
calc_avg = cumulative_average_maker()
n = int(input("Enter count of numbers n: "))
for _ in range(n):
    val = int(input("Enter number: "))
    calc_avg(val)
