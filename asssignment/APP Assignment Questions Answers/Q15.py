# Question 15: Reverse Bits
# Question
# Reverse bits of a given 32 bits signed integer.
# Constraints: 0 <= n <= 2³¹ - 2, n is even.
# Example 1: n = 43261596 → 964176192
# Example 2: n = 2147483644 → 1073741822

def reverseBits(n):
    res = 0
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
    return res

print(reverseBits(43261596))   # 964176192
print(reverseBits(2147483644)) # 1073741822
