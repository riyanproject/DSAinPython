#Memoization = “Memory + Optimization”
def fib(n, memo={}):
    # Step 1: Check if already computed
    if n in memo:
        return memo[n]
    
    # Step 2: Base case
    if n <= 1:
        return n
    
    # Step 3: Recursive case (break into subproblems)
    memo[n] = fib(n-1, memo) + fib(n-2, memo)
    
    # Step 4: Return stored result
    return memo[n]

print(fib(10))

#Tabulation = Bottom-Up Approach
"""Top-Down (Memoization) → Start big, go smaller (recursion).
Bottom-Up (Tabulation) → Start small, go bigger (iteration)."""
def fib(n):
    dp = [0, 1]
    for i in range(2, n+1):
        dp.append(dp[i-1] + dp[i-2])
    return dp[n]

print(fib(10))