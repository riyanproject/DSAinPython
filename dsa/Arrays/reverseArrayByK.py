def reverse_array_by_k(arr,k):
    n=len(arr)
    k=k%n # in case k is greater than n
    return arr[-k:] + arr[:-k] #right rotation     #Introduces slicing, modular indexing, and in-place reversal — medium difficulty
    return arr[k:] + arr[:k] #left rotation        #time complexity O(n) #space complexity O(n)

array = [1,2,3,4,5,6,7]
k = 3
reversed_array_right = reverse_array_by_k(array,k)
print("reverse array by k(right rotation):",reversed_array_right)

reversed_array_left=reverse_array_by_k(array,-k)
print("reverse array by k(left rotation):",reversed_array_left)
