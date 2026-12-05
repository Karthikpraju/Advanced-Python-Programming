# Question 45: Climbing Stairs with Step Patterns
# Question
# You are climbing a staircase. It takes n steps to reach the top. Each time, you can either climb 1 step, or
# climb 2 steps.
#   1. Determine the total number of distinct ways to reach the top
#   2. Also print all possible patterns of steps used to reach the top
# Constraints: 1 ≤ n ≤ 45
# Example 1: n = 2 → Total Ways: 2 (1 + 1, 2)
# Example 2: n = 3 → Total Ways: 3 (1 + 1 + 1, 1 + 2, 2 + 1)
# Example 3: n = 4 → Total Ways: 5

def climb_stairs(n):
    # Total ways using DP
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    print(f"Total Ways: {b}")

     # Print all patterns (practical for moderate n)
     patterns = []






     def backtrack(rem, path):
         if rem == 0:
             patterns.append(" + ".join(map(str, path)))
             return
         if rem >= 1:
             backtrack(rem - 1, path + [1])
         if rem >= 2:
             backtrack(rem - 2, path + [2])

     backtrack(n, [])
     print("Patterns:")
     for p in patterns:
         print(p)

climb_stairs(3)
