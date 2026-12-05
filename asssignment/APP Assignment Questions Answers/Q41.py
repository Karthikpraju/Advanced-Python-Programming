# Question 41: Find All Words in Grid
# Question
# You are given a 2D grid board (m × n) of characters and a list of words words[]. Return all words
# that can be formed in the grid by moving in 4 directions (up, down, left, right) without reusing the same
# cell in a word.
# Constraints: 1 ≤ m, n ≤ 12, 1 ≤ words.length ≤ 3 × 10⁴ , 1 ≤ word.length ≤ 10
# Example 1: board =
# [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]],
# words = ["oath","pea","eat","rain"] → ["eat","oath"]
# Example 2: board = [["a","b"],["c","d"]], words = ["abcb"] → []

def findWords(board, words):
    trie = {}
    for w in words:
        node = trie
        for ch in w:
            node = node.setdefault(ch, {})
        node["#"] = w

     m, n = len(board), len(board[0])
     res = []

     def dfs(r, c, parent):
         ch = board[r][c]
         node = parent.get(ch)
         if not node:
             return
         if "#" in node:
             res.append(node.pop("#"))
         board[r][c] = "*"
         for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
             nr, nc = r + dr, c + dc
             if 0 <= nr < m and 0 <= nc < n and board[nr][nc] != "*":
                 dfs(nr, nc, node)
         board[r][c] = ch
         if not node:
             parent.pop(ch)

     for r in range(m):





         for c in range(n):
             dfs(r, c, trie)
     return res
