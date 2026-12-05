# Question 39: Matrix Chain Multiplication
# Question
# You are given a sequence of matrices A₁ , A₂ , A₃ , ..., Aₙ where Aᵢ has dimensions pᵢ₋ ₁ × pᵢ.
# Determine the minimum number of scalar multiplications needed to multiply the entire chain, and print
# the optimal parenthesization and step-by-step multiplication sequence.
# Constraints: 1 ≤ n ≤ 100, matrix dimensions are positive integers.
# Example 1: Dimensions = [10, 30, 5, 60] → Minimum Cost: 4500, ((A1 × A2) × A3)
# Example 2: Dimensions = [40, 20, 30, 10, 30] → Minimum Cost: 26000, ((A1 × (A2 ×
# A3)) × A4)

def matrix_chain_order(p):
    n = len(p) - 1
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    split = [[0] * (n + 1) for _ in range(n + 1)]

     for length in range(2, n + 1):
         for i in range(1, n - length + 2):
             j = i + length - 1
             dp[i][j] = float('inf')
             for k in range(i, j):
                 cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]
                 if cost < dp[i][j]:
                     dp[i][j] = cost
                     split[i][j] = k

     def build_paren(i, j):
         if i == j:
             return f"A{i}"
         k = split[i][j]
         return f"({build_paren(i, k)} x {build_paren(k + 1, j)})"

     print("Minimum Cost:", dp[1][n])
     print("Optimal Parenthesization:", build_paren(1, n))

matrix_chain_order([10, 30, 5, 60])
