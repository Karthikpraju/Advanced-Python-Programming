# Question 4: Decode Ways with Pattern Generation
# Question
# You have intercepted a secret message encoded as a string s containing only digits. The message is
# decoded using the mapping: "1" → 'A', "2" → 'B', …, "26" → 'Z'
# Your Task:
#   1. Compute the total number of ways to decode the string
#   2. Also print all possible decoded strings (patterns)
# A decoding is valid only if:
#    No segment starts with '0'
#    Valid numbers are from 1 to 26 only
# Constraints: 1 ≤ s.length ≤ 100, s contains only digits, Output fits in 32-bit integer.
# Example 1: s = "12" → Total Ways: 2, Decoded Strings: AB, L
# Example 2: s = "226" → Total Ways: 3, Decoded Strings: BBF, BZ, VF
# Example 3: s = "11106" → Total Ways: 2, Decoded Strings: AAJF, KJF
# Example 4: s = "06" → Total Ways: 0, Decoded Strings: None

def decode_ways_and_patterns(s):
    n = len(s)
    # Part 1: DP for total ways
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        if s[i - 1] != '0':
            dp[i] += dp[i - 1]
        if i >= 2 and '10' <= s[i - 2:i] <= '26':
            dp[i] += dp[i - 2]

      # Part 2: Backtracking for all patterns
      patterns = []






     def backtrack(idx, path):
         if idx == n:
             patterns.append("".join(path))
             return
         if s[idx] == '0':
             return
         # Single digit
         num1 = int(s[idx])
         path.append(chr(64 + num1))
         backtrack(idx + 1, path)
         path.pop()
         # Two digits
         if idx + 1 < n and 10 <= int(s[idx:idx + 2]) <= 26:
             num2 = int(s[idx:idx + 2])
             path.append(chr(64 + num2))
             backtrack(idx + 2, path)
             path.pop()

     backtrack(0, [])
     print(f"Total Ways: {dp[n]}")
     print("Decoded Strings:")
     if patterns:
         for p in patterns:
             print(p)
     else:
         print("None")

decode_ways_and_patterns("226")
