# Question 20: Word Break with Pattern Generation
# Question
# You are given:
#    A string s
#    A dictionary of strings wordDict
#
#
#
#
#
#
# Your task is to:
#   1. Determine whether the string s can be segmented into a space-separated sequence of one or
#      more dictionary words
#   2. If possible, also print all valid segmentations (patterns)
# You are allowed to reuse words from the dictionary multiple times.
# Constraints: 1 ≤ s.length ≤ 300, 1 ≤ wordDict.length ≤ 1000, 1 ≤
# wordDict[i].length ≤ 20.
# Example 1: s = "AmritaMysuru", wordDict = ["Amrita", "Rita", "Mysuru"] → true,
# Amrita rita Mysuru (Note: case-insensitive match in Example 1)
# Example 2: s = "applepenapple", wordDict = ["apple","pen"] → true, apple pen
# apple
# Example 3: s = "catsanddog", wordDict = ["cat","cats","and","sand","dog"] →
# true, cats and dog, cat sand dog
# Example 4: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"] →
# false, None

def word_break_all(s, wordDict):
    word_set = set(w.lower() for w in wordDict)
    memo = {}

      def dfs(start):
          if start in memo:
              return memo[start]
          if start == len(s):
              return [""]
          res = []
          for end in range(start + 1, len(s) + 1):
              word = s[start:end]
              if word.lower() in word_set:
                   for sub in dfs(end):
                       res.append(word + (" " + sub if sub else ""))
          memo[start] = res
          return res

    segmentations = dfs(0)
    can_segment = len(segmentations) > 0
    print("Can Segment:", str(can_segment).lower())
    print("Segmentations:", "\n".join(segmentations) if can_segment else
"None")

word_break_all("catsanddog", ["cat", "cats", "and", "sand", "dog"])
