# Question 7: Minimize Maximum Consecutive Zeros with Construction
# Question
# You are given two integers:
#    L → length of a binary string
#    K → number of ones (1s) in the string
# The remaining positions (L − K) are filled with zeros (0s).
# Your tasks are:
#   1. Generate all possible binary strings of length L containing exactly K ones.
#   2. For each string, determine the length of the longest contiguous block of zeros.
#   3. Identify the optimal arrangement(s) such that this maximum zero block is minimized.
# Constraints: 1 ≤ L ≤ 15, 0 ≤ K ≤ L
# Example 1: Input: 4 2 → Optimal Arrangement(s): 1010, 0110, 0101, Minimum Longest Zero
# Block: 1
# Example 2: Input: 5 0 → 00000, Min Longest Zero Block: 5
# Example 3: Input: 5 5 → 11111, Min Longest Zero Block: 0

from itertools import combinations

def solve_binary_strings(L, K):
    all_strings = []
    min_max_zeros = L + 1
    optimal_strings = []

     for ones_positions in combinations(range(L), K):
         chars = ['0'] * L
         for pos in ones_positions:
             chars[pos] = '1'
         s = "".join(chars)
         max_zeros = max(len(part) for part in s.split('1'))
         all_strings.append((s, max_zeros))

           if max_zeros < min_max_zeros:
               min_max_zeros = max_zeros
               optimal_strings = [s]
           elif max_zeros == min_max_zeros:
               optimal_strings.append(s)

     print("Possible Strings:")






     for s, mz in all_strings:
         print(f"{s} -> max zeros = {mz}")
     print("Optimal Arrangement(s):", ", ".join(optimal_strings))
     print("Minimum Longest Zero Block:", min_max_zeros)

solve_binary_strings(4, 2)
