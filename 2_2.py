w = list(map(int, input("Weights: ").split()))
v = list(map(int, input("Values: ").split()))
W = int(input("Capacity: "))
dp = [0] * (W + 1)
for i in range(len(w)):
    for j in range(W, w[i]-1, -1):
        dp[j] = max(dp[j], v[i] + dp[j-w[i]])
print(dp[W])
