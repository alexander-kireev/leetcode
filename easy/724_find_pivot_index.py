def pivotIndex(nums: list[int]) -> int:
    total_sum = sum(nums)
    prefix = 0

    for i, num in enumerate(nums):
        
        right = total_sum - num - prefix

        if prefix == right:
            return i

        prefix += num
        
    return -1


tests = [
    ([1, 7, 3, 6, 5, 6], 3),
    ([1, 2, 3], -1),
    ([2, 1, -1], 0),
    ([1, -1, 2], 2),
    ([5], 0),
    ([0, 0, 0], 0),
    ([-1, -1, -1, -1, -1, 0], 2),
    ([2, 3, -5, 0], 3),
    ([4, 2, 0, 2, 4], 2),
    ([1, -1, 0, 0], 2),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = pivotIndex(nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )