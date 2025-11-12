def find_missing_number(arr):
    n = len(arr)
    total = n * (n + 1) // 2      #sum of natural numbers formula
    sum_of_arr = sum(arr)
    """calculating sum without built-in function
    sum_of_arr = 0
    for num in arr:
        sum_of_arr += num
    """

    return total - sum_of_arr         #time complexity O(n) #space complexity O(1)

arr = [1,2,3,4,6,7,8]
print("missing number in array:",find_missing_number(arr))

#xor method (optional)
def find_missing_number_xor(arr):
    n = len(arr)
    xor_full = 0
    xor_arr = 0
    for i in range(1, n + 2):
        xor_full ^= i
    for num in arr:
        xor_arr ^= num
    return xor_full ^ xor_arr

print("missing number in array (xor method):", find_missing_number_xor(arr))
