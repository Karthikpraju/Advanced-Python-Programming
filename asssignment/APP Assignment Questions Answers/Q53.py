# Question 53: Longest Substring Without Repeating Characters Using Sliding
# Window Technique
# Question
# You are given a string s. Your task is to find the length of the longest substring that contains no
# repeating characters using the Sliding Window Technique and a Boolean visited array of size 26.
# Constraints: 0 ≤ s.length ≤ 10⁵ , lowercase English letters (a-z).
# Example 1: "abcabcbb" → 3
# Example 2: "bbbbb" → 1
# Example 3: "pwwkew" → 3

def longest_unique_substring(s):
    visited = [False] * 26
    left = 0
    max_len = 0

     for right in range(len(s)):
         idx = ord(s[right]) - ord('a')
         while visited[idx]:
             visited[ord(s[left]) - ord('a')] = False
             left += 1
         visited[idx] = True
         max_len = max(max_len, right - left + 1)

     return max_len

s = input("Enter string: ").strip()
print("Length of the longest unique substring:",
longest_unique_substring(s))
