def two_sum(nums, target):
    hash_map = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in hash_map:
            return [hash_map[complement], i]
        hash_map[num] = i

print(two_sum([2, 7, 11, 15], 9))