# Question 28: Valid Anagram
# Question
# You are given two strings: s and t. Your task is to determine whether t is an anagram of s. An anagram
# is a word or phrase formed by rearranging the letters of another word using all original characters
# exactly once without adding or removing any characters.
# Constraints: 1 ≤ s.length, t.length ≤ 5 × 10⁴ , lowercase English letters.
# Example 1: s = "anagram", t = "nagaram" → true
# Example 2: s = "rat", t = "car" → false

from collections import Counter

def isAnagram(s, t):
    return len(s) == len(t) and Counter(s) == Counter(t)

print(isAnagram("anagram", "nagaram")) # True
print(isAnagram("rat", "car"))         # False
