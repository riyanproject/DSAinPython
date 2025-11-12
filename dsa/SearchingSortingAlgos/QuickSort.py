#	Logic: Pick a pivot → partition elements around it → recurse on both halves.

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [i for i in arr if i < pivot]
        middle = [i for i in arr if i==pivot]
        right = [i for i in arr if i > pivot]
        return quick_sort(left) + middle + quick_sort(right)
# Example usage
if __name__ == "__main__":
    sample_array = [3,6,8,10,1,2,1]
    sorted_array = quick_sort(sample_array)
    print("Sorted array is:", sorted_array)

#🕒 Time Complexity: O(n log n) on average
#💾 Space Complexity: O(log n) due to recursion stack

