coins = sorted(set(map(int, input("Coins: ").split())))
n = int(input("Amount: "))
dp = [1] + [0]*n
for c in coins:
    if c > 0:
        for i in range(c, n+1):
            dp[i] += dp[i-c]
print(dp[n])
