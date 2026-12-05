# Question 23: Sum of Cubes in a Given Range
# Question
# You are given two integers a and b representing a range. Your task is to compute the sum of cubes of all
# integers from a to b (inclusive): a³ + (a + 1)³ + (a + 2)³ + ⋯ + b³.
# Constraints: 1 ≤ a ≤ b ≤ 10⁵
# Example 1: 4 9 → 1989
# Example 2: 1 3 → 36
# Example 3: 5 5 → 125

def sum_of_cubes_range(a, b):
    def sum_to(n):
        s = n * (n + 1) // 2
        return s * s
    return sum_to(b) - sum_to(a - 1)

print(sum_of_cubes_range(4, 9)) # 1989
print(sum_of_cubes_range(1, 3)) # 36
print(sum_of_cubes_range(5, 5)) # 125
