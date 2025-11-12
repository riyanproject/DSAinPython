#inserting the key element at its correct position in the sorted part of the array
#Build the sorted array one element at a time.
#Like sorting playing cards in your hand — take one, insert it where it belongs.

def insertion_sort(arr):
    for i in range(1, len(arr)):           # Start from 2nd element (index 1)
        key = arr[i]                       # The element to insert in the right place
        j = i - 1                          # Compare with previous elements

        while j >= 0 and arr[j] > key:     # Shift elements that are greater than key
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key                   # Place key in its correct position
    return arr

# Example usage:
if __name__ == "__main__":
    sample_array = [12, 11, 13, 5, 6]
    sorted_array = insertion_sort(sample_array)
    print("Sorted array is:", sorted_array)

#🕒 Time Complexity: O(n^2) 
#💾 Space Complexity: O(1)