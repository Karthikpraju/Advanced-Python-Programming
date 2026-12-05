# Question 33: Plus One
# Question
# You are given a large integer represented as an integer array digits, where each digits[i] is the
# iᵗʰ digit of the integer. The digits are ordered from most significant to least significant in left-to-right
# order. The large integer does not contain any leading 0's. Increment the large integer by one and return
# the resulting array of digits.
# Constraints: 1 <= digits.length <= 100, 0 <= digits[i] <= 9, no leading 0's.
# Example 1: [1,2,3] → [1,2,4] |
# Example 2: [4,3,2,1] → [4,3,2,2] |
# Example 3: [9] → [1,0]

def plusOne(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits

print(plusOne([1, 2, 3])) # [1, 2, 4]
print(plusOne([9]))       # [1, 0]
