def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
# The above recursive approach has an exponential time complexity O(2^n)
#exaple case
n = 10
print("Fibonacci of", n, "using naive recursion is:", fib(n))