# Question 36: Generate Parentheses
# Question
# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
# Constraints: 1 <= n <= 8
# Example 1: n = 3 → ["((()))","(()())","(())()","()(())","()()()"]
# Example 2: n = 1 → ["()"]

def generateParenthesis(n):
    res = []
    def backtrack(s, open_c, close_c):
        if len(s) == 2 * n:
             res.append(s)
             return
        if open_c < n:
             backtrack(s + "(", open_c + 1, close_c)
        if close_c < open_c:
             backtrack(s + ")", open_c, close_c + 1)

     backtrack("", 0, 0)
     return res

print(generateParenthesis(3))
