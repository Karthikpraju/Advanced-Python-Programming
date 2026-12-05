# Question 34: String Transformation with Given Substring
# Question
# You are given a string s consisting of lowercase English letters and a substring sub which is guaranteed
# to be a contiguous part of s. Replace each character in the substring with its previous character in the
# English alphabet ('b' → 'a', 'c' → 'b', …, 'a' → 'z'). Apply the transformation only on
# the given substring and return the resulting string.
# Constraints: 1 ≤ length of s ≤ 10⁵ , sub is a valid substring of s.
# Example 1: s = "hackerrank", sub = "hack" → gzbjerrank
# Example 2: s = "programming", sub = "gram" → profqzlming
# Example 3: s = "apple", sub = "a" → zpple

def transform_substring(s, sub):
     transformed = "".join('z' if ch == 'a' else chr(ord(ch) - 1) for ch in
sub)
     return s.replace(sub, transformed, 1)

print(transform_substring("hackerrank", "hack"))                   # gzbjerrank
print(transform_substring("programming", "gram"))                  # profqzlming
print(transform_substring("apple", "a"))                           # zpple
