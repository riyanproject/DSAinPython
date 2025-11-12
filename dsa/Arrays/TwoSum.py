def two_sum(arr, k):   
    seen = set()               #sets usage(like hash map)
    pairs = []          #list to store pairs
    for num in arr:
        diff = k-num
        if diff in seen:
            pairs.append((diff,num))
        seen.add(num)
    return pairs          #time complexity O(n) #space complexity O(n)

arr = [1,2,3,4,5,6,7,8,9]
k = 10
print("pairs with sum", k, ":", two_sum(arr, k)) 
