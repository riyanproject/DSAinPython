#Find the minimum element in each pass and place it at the correct position.
def selectionSort(arr):
    n=len(arr)
    for i in range (n):
        min_index=i
        for j in range (i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]   #swapping
    return arr

# Example usage
arr = [64, 25, 12, 22, 11]      
print("Sorted array is:", selectionSort(arr))
#🕒 Time Complexity: O(n^2
#💾 Space Complexity: O(1)
