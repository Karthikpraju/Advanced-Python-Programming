# Question 21: Number of 1 Bits
# Question
# Given a positive integer n, write a function that returns the number of set bits in its binary
# representation (also known as the Hamming weight).
# Constraints: 1 <= n <= 2³¹ - 1
# Example 1: n = 11 → 3
# Example 2: n = 128 → 1
# Example 3: n = 2147483645 → 30

def hammingWeight(n):
    count = 0
    while n:
        n &= (n - 1)
        count += 1
    return count

print(hammingWeight(11))         # 3
print(hammingWeight(128))        # 1
print(hammingWeight(2147483645)) # 30
