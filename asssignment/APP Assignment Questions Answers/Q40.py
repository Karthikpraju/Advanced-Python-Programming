# Question 40: Validate and complete a 9×9 Sudoku Board
# Question
# You are given a partially filled 9 × 9 Sudoku board, where each cell contains '1'–'9' or '.'.
#
#
#
#
#
#
#
#   1. Validate whether the given Sudoku board is valid based on Sudoku rules
#   2. If valid, fill all empty cells ('.') to generate a complete valid Sudoku solution
#   3. Print the completed Sudoku board in proper table format
#   4. If invalid, return false and specify the reason
# Constraints: board.length == 9, board[i].length == 9, board[i][j] ∈ {'1'–'9',
# '.'}

def validate_and_solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
             val = board[r][c]
             if val == '.':
                 continue
             b = (r // 3) * 3 + (c // 3)
             if val in rows[r]:
                 print(f"Valid Sudoku: false\nReason: Duplicate '{val}' in
row {r}")
                 return False
             if val in cols[c]:
                 print(f"Valid Sudoku: false\nReason: Duplicate '{val}' in
column {c}")
                 return False
             if val in boxes[b]:
                 print(f"Valid Sudoku: false\nReason: Duplicate '{val}' in
3x3 sub-grid {b}")
                 return False
             rows[r].add(val); cols[c].add(val); boxes[b].add(val)

    def solve(r=0, c=0):
        if r == 9: return True
        nr, nc = (r, c + 1) if c < 8 else (r + 1, 0)
        if board[r][c] != '.':
            return solve(nr, nc)
        b = (r // 3) * 3 + (c // 3)
        for ch in map(str, range(1, 10)):
            if ch not in rows[r] and ch not in cols[c] and ch not in
boxes[b]:
                board[r][c] = ch
                rows[r].add(ch); cols[c].add(ch); boxes[b].add(ch)
                if solve(nr, nc):
                     return True
                board[r][c] = '.'
                rows[r].remove(ch); cols[c].remove(ch); boxes[b].remove(ch)
        return False

     solve()
     print("Valid Sudoku: true\nCompleted Sudoku:")






    for i, row in enumerate(board):
        if i in (3, 6): print("-" * 21)
        print(" ".join(row[0:3]) + " | " + " ".join(row[3:6]) + " | " + "
".join(row[6:9]))
    return True
