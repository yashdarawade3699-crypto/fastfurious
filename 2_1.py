p = list(map(int, input("Prices for lengths 1 to n: ").split()))
n = len(p)
dp = [0] * (n + 1)
for i in range(1, n + 1):
    dp[i] = max(p[j-1] + dp[i-j] for j in range(1, i+1))
print(dp[n])
