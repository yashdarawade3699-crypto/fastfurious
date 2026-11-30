a = list(map(int, input("House amounts: ").split()))
dp = [0]*(len(a)+1)
for i in range(1,len(a)+1):
    dp[i] = max(dp[i-1], a[i-1]+(dp[i-2] if i>=2 else 0))
print(dp[-1])
