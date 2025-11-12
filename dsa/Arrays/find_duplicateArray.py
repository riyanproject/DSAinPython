def find_duplicates(arr):
    seen = set()             #sets usage 
    duplicates = set()        

    for num in arr:          #time complexity O(n)
        if num in seen:     #average case O(1)
            duplicates.add(num)
        else:
            seen.add(num)
    return duplicates

arr = [1,2,3,4,5,3,2,1,6,7,8,9,8]
print("duplicates in array:",find_duplicates(arr))
