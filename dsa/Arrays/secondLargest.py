def second_largest(arr):
    largest  = second = float('-inf')
    for num in arr:
        if num > largest:
            second = largest 
            largest = num
        elif largest > num > second:
            second = num
    return second if second != float('-inf')else "no second largest"

arr = [12,34,45,67,89,90]
print("second largest:",second_largest(arr))