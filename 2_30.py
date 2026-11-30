# Allowed moves: right and down.
m, n = map(int, input("Rows columns: ").split())
a = [list(map(int, input().split())) for _ in range(m)]
dp = [[float("inf")]*n for _ in range(m)]
for i in range(m):
    for j in range(n):
        if i == j == 0:
            dp[i][j] = a[i][j]
        else:
            up = dp[i-1][j] if i else float("inf")
            left = dp[i][j-1] if j else float("inf")
            dp[i][j] = a[i][j] + min(up, left)
print(dp[-1][-1])
