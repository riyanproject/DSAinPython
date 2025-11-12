def remove_duplicates(arr):
    result = []
    for num in arr:
        if num not in result:
            result.append(num)
    return result

arr = [1, 1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(arr))

# Time Complexity: O(n^2) due to the 'in' operation inside the loop
# Space Complexity: O(n) for the result list

def remove_duplicates(arr):
    return list(set(arr))

arr = [1, 1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(arr))