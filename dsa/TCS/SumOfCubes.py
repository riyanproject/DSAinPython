# input i ,j
"""process loop from i to j and cubing and add to sum
outbut number"""
def sum_of_cubes(i, j):
    total = 0
    for num in range(i,j+1):
        total += num ** 3
    return total
# Example usage
i = int(input("Enter i: "))
j = int(input("Enter j: "))
print(f"Sum of cubes from {i} to {j} is:", sum_of_cubes(i, j))