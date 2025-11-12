#taking input
# Find the sum of first N Fibonacci elements

def fibonacci_sum(n):
    a, b = 0, 1
    total = a + b
    for i in range(3, n + 1):
        temp = a + b
        total += temp
        a = b
        b = temp
    return total

# Main code
n = int(input("Enter n: "))
print(f"Sum of first {n} Fibonacci numbers is:", fibonacci_sum(n))