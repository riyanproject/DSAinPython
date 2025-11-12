# Distinct values of subarray using bitwise OR

def distinct_subarray_OR(arr):
    result = set()          # To store all distinct OR results
    previous_value = set()  # OR values that end at the previous element

    for n in arr:
        # Compute all OR combinations including current number ex 1 or 2 = 3
        previous_value = {n | x for x in previous_value} | {n}
        result |= previous_value  # Union with total result set

    return len(result)


# Example
arr = [1, 2, 4]
print(distinct_subarray_OR(arr))