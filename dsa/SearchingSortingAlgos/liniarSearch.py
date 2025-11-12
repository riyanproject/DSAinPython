def linear_search(arr, target):  #easy liniarly
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [10, 20, 30, 40, 50]
target = 30
print("Element found at index:", linear_search(arr, target))

#🕒 Time Complexity: O(n)
#💾 Space Complexity: O(1)