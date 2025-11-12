array = [1, 2, 3, 4, 5]
n = len(array)
for i in range(n//2):
    # swap first to last and last to first
    array[i], array[n-1-i] = array[n-1-i], array[i]         #Indexing, swapping
                                                            #time complexity O(n) #space complexity O(1)
print("reversed array:", array)

#reverse using slicing
array = [1, 2, 3, 4, 5]
reversed_array = array[::-1]
print("reversed array using slicing:", reversed_array)

#reverse by n places (slicing method)
def reversebyn(arr):
    n=len(arr)
    return arr[n:] + arr[:n]  #time complexity O(n) #space complexity O(n)