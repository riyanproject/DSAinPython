#epeatedly bubbling and swapping adjacent elements if they are in the wrong order.

def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range (0, n-i-1): #Because after every pass, the largest element “bubbles” to the end, so we don’t need to check it again
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]   #swapping
    return arr
# Example usage
arr = [64, 34, 25, 12, 22, 11, 90]
print("Sorted array is:", bubble_sort(arr))

#🕒 Time Complexity: O(n^2)
#💾 Space Complexity: O(1)
