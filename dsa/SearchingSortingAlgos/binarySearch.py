#low high mid return mid only
def binarySearch(arr,target):
    low,high = 0 , len(arr)-1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid-1
    return -1

# Example usage
arr = [1,2,3,4,5,6,7,8,9,10]
target = 7
result = binarySearch(arr,target)
print("Element found at index:", result)  # Output: Element found at index: 6

#🕒 Time Complexity: O(log n)
#💾 Space Complexity: O(1)

# recursive approach
def binary_search_recursive(arr, low, high, target):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, mid + 1, high, target)
    else:
        return binary_search_recursive(arr, low, mid - 1, target)

arr = [10, 20, 30, 40, 50]
target = 20
print("Element found at index:", binary_search_recursive(arr, 0, len(arr)-1, target))