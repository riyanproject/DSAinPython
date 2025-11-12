def reverseDigit(n, rev =0 ):
    if n== 0:
        return rev
    else:
        rev = rev *10 + n % 10   # rev*10 -> updates rev place from units to tens , n% 10 -> gets last digit
        return reverseDigit(n//10, rev)  # n//10 -> removes last digit
# Example usage
if __name__ == "__main__":
    number = 1234
    reversed_number = reverseDigit(number)
    print("Reversed Number is:", reversed_number)