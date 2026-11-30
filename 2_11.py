memo = {0: 0, 1: 1}
def fib(n):
    if n not in memo:
        memo[n] = fib(n-1) + fib(n-2)
    return memo[n]
n = int(input("N: "))
for i in range(n):
    print(fib(i), end=" ")
