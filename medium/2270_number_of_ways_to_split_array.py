def waysToSplitArray(nums: list[int]) -> int:
    right = sum(nums)
    ways = 0
    left = 0

    for i in range(len(nums) - 1):
        left += nums[i]
        right -= nums[i]

        if left >= right:
            ways += 1

    return ways


tests = [
    ([10, 4, -8, 7], 2),
    ([2, 3, 1, 0], 2),
    ([-1, -2, -3], 2),
    ([0, 0, 0, 0], 3),
    ([1, 2, 3, 4], 1),
    ([-5, 1, 2], 0),
    ([3, -4, 1, 0], 2),
    ([5, 5], 1),
    ([1, 2], 0),
    ([0, -1], 1),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = waysToSplitArray(nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )