coins = list(map(int, input("Coins: ").split()))
n = int(input("Amount: "))
dp = [0] + [float("inf")]*n
for i in range(1, n+1):
    for c in coins:
        if 0 < c <= i:
            dp[i] = min(dp[i], 1 + dp[i-c])
print(dp[n] if dp[n] != float("inf") else -1)
