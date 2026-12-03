n, m = map(int, input().split())  # n = cols, m = rows (confirm your input order)
dp = [[0] * n for _ in range(m)]

# base cases: there's 1 way to reach any cell in first row/first column
for i in range(m):
    dp[i][0] = 1
for j in range(n):
    dp[0][j] = 1

# fill remaining cells
for i in range(1, m):
    for j in range(1, n):
        dp[i][j] = dp[i-1][j] + dp[i][j-1]

for i in range(m):
    for j in range(n):
        print(dp[i][j], end=" ")
    print()


