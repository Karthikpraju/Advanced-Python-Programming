# Question 32: Toggle K-th Bit
# Question
# XOR flips the selected bit.
# Example 1: n = 5, k = 1 → 7 (101 → 111)
# Example 2: n = 4, k = 2 → 0 (100 → 000)

def toggle_kth_bit(n, k):
    return n ^ (1 << k)

print(toggle_kth_bit(5, 1)) # 7
print(toggle_kth_bit(4, 2)) # 0
