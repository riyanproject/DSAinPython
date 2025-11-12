def sumofDigits(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sumofDigits(n // 10) #	n % 10 → gives the last digit and n // 10 → removes the last digit

# Example usage
if __name__ == "__main__":
    print(sumofDigits(1234))  # Output: 10