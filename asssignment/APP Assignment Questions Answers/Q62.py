# Question 62: Rat in a Maze Using Backtracking
# Question
# A rat is placed at the top-left corner (0, 0) of an N × N maze and needs to reach (N-1, N-1). 1
# represents an open path and 0 represents a blocked cell. The rat can move in four directions: Up, Down,
# Left, and Right. Write a Python program using Backtracking to find and display a valid solution path, or
# print "No solution exists" if blocked.
# Constraints: 2 ≤ N ≤ 10, maze[i][j] is 0 or 1, cannot visit a cell more than once.
# Example 1: maze = [[1,0,0,0],[1,1,0,1],[0,1,0,0],[1,1,1,1]] → Solution Path printed
# as 1s.
# Example 2: maze = [[1,0,0],[0,0,0],[0,0,1]] → No solution exists

def solve_maze(maze):
    n = len(maze)
    sol = [[0] * n for _ in range(n)]

       def is_safe(r, c):
           return 0 <= r < n and 0 <= c < n and maze[r][c] == 1 and sol[r][c]
== 0

       def backtrack(r, c):
           if r == n - 1 and c == n - 1 and maze[r][c] == 1:
               sol[r][c] = 1
               return True
           if is_safe(r, c):
               sol[r][c] = 1
               for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                   if backtrack(r + dr, c + dc):
                        return True
               sol[r][c] = 0
           return False

       if backtrack(0, 0):
           print("Solution Path:")
           for row in sol:
               print(" ".join(map(str, row)))
       else:
           print("No solution exists")







solve_maze([[1,0,0,0],[1,1,0,1],[0,1,0,0],[1,1,1,1]])
