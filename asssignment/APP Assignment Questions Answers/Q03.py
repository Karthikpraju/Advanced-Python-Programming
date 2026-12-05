# Question 3: Regular Expression Matching
# Question
# Given an input string s and a pattern p, implement regular expression matching with support for '.'
# and '*' where:
#    '.' Matches any single character.
#    '*' Matches zero or more of the preceding elements.
# Return a boolean indicating whether the matching covers the entire input string (not partial).
# Constraints:
#    1 <= s.length <= 20
#    1 <= p.length <= 20
#    s contains only lowercase English letters.
#    p contains only lowercase English letters, '.', and '*'.
#    It is guaranteed for each appearance of the character '*', there will be a previous valid character to
#       match.
# Example 1: s = "abcd", p = ".*" → true
# Example 2: s = "mississippi", p = "misisp*." → false
# Example 3: s = "aa", p = "a" → false

def isMatch(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True

     for j in range(2, n + 1):
         if p[j - 1] == '*':
             dp[0][j] = dp[0][j - 2]

     for i in range(1, m + 1):






          for j in range(1, n + 1):
              if p[j - 1] == s[i - 1] or p[j - 1] == '.':
                  dp[i][j] = dp[i - 1][j - 1]
              elif p[j - 1] == '*':
                  dp[i][j] = dp[i][j - 2]
                  if p[j - 2] == s[i - 1] or p[j - 2] == '.':
                      dp[i][j] = dp[i][j] or dp[i - 1][j]
      return dp[m][n]

print(isMatch("abcd", ".*"))           # True
print(isMatch("mississippi", "misisp*.")) # False
