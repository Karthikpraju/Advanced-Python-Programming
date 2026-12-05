# Question 25: Count Trailing Zeros in Binary
# Question
# Trailing zeros are counted from the rightmost side until the first '1' appears.
# Example 1: n = 8 (1000) → 3
# Example 2: n = 12 (1100) → 2

def count_trailing_zeros(n):
    if n == 0:
        return 1
    count = 0
    while (n & 1) == 0:
        count += 1
        n >>= 1
    return count

print(count_trailing_zeros(8)) # 3
print(count_trailing_zeros(12)) # 2
