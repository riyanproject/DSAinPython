array = [1,2,3,4,2,5,6,5,7]

min_value = array[0]        
max_value = array[0]
for i in array:               #iteration, comparison logic         
    if i < min_value:          #time complexity O(n) #space complexity O(1)
        min_value = i
    if i > max_value:
        max_value = i
print("min value:",min_value)
print("max value:",max_value)

# min max in 2d array
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
min_value = matrix[0][0]
max_value = matrix[0][0]
for row in matrix:
    for i in row:
        if i < min_value:
            min_value = i
        if i > max_value:
            max_value = i

print("min value in matrix:",min_value)
print("max value in matrix:",max_value)

