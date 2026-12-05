# Question 2: Find Palindromes in a Given Range
# Question
#    You are given two integers m and n representing a range.
#    Your task is to find and return all numbers within the range [m, n] that are palindromes.
#    A number is a palindrome if it reads the same forward and backward.
# Constraints: 0 ≤ m ≤ n ≤ 10⁶
# Example 1: Input: m = 10, n = 50 | Output: [11, 22, 33, 44]
# Example 2: Input: m = 100, n = 150 | Output: [101, 111, 121, 131, 141]
# Example 3: Input: m = 1, n = 9 | Output: [1,2,3,4,5,6,7,8,9]

def find_palindromes(m, n):
    palindromes = []
    for num in range(m, n + 1):
        s = str(num)
        if s == s[::-1]:
            palindromes.append(num)
    return palindromes

print(find_palindromes(10, 50))   # [11, 22, 33, 44]
print(find_palindromes(100, 150)) # [101, 111, 121, 131, 141]
