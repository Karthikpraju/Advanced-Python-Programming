# Question 9: Palindromic Substrings with Pattern Listing
# Question
# You are given a string s consisting of lowercase English letters. A palindrome is a string that reads the
# same forward and backward. A substring is a contiguous sequence of characters within the string.
# Your Task:
#   1. Count the total number of palindromic substrings in the string
#   2. Also print all palindromic substrings (patterns)
# Duplicate substrings at different positions should be counted separately.
# Constraints: 1 ≤ s.length ≤ 1000, s consists only of lowercase English letters.
# Example 1: s = "ababa" → Total Count: 9 (a, b, a, b, a, aba, bab, aba, ababa)
# Example 2: s = "racecar" → Total Count: 10
# Example 3: s = "level" → Total Count: 7

def palindromic_substrings(s):
    results = []
    n = len(s)

     def expand(left, right):
         while left >= 0 and right < n and s[left] == s[right]:
             results.append(s[left:right + 1])
             left -= 1
             right += 1

     for i in range(n):
         expand(i, i)     # Odd length
         expand(i, i + 1) # Even length

     print(f"Total Count: {len(results)}")
     print("Palindromic Substrings:")
     for sub in results:
         print(sub)

palindromic_substrings("ababa")
