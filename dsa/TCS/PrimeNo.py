# Print all prime numbers less than n

def primes_less_than_n(n):
    for num in range(2, n):
        for i in range(2, int(num ** 0.5) + 1):  # or from 2 to num
            if num % i == 0:
                break
        else:
            print(num, end=" ")

# Example
n = int(input("Enter n: "))
print(f"Prime numbers less than {n}:")
primes_less_than_n(n)

#time complexity O(n√n)
#space complexity O(1)