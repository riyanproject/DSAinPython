def move_zeroes(arr):
    j=0
    for i in range (len(arr)):
        if arr[i] != 0:                      #time complexity O(n) #space complexity O(1)
            arr[i],arr[j] = arr[j],arr[i]    # 2pointer swap
            j+=1
    return arr 

arr = [0,1,0,3,12]
print("array after moving zeroes to end:",move_zeroes(arr))