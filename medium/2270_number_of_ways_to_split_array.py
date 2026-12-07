def waysToSplitArray(nums):
    ways = 0

    total = sum(nums)
    left = 0

    for num in nums[:-1]:
        left += num

        if left >= total - left:
            ways += 1

    return ways


tests = [
    ([10, 4, -8, 7], 2),
    ([2, 3, 1, 0], 2),
    ([0, 0, 0], 2),
    ([1, 1], 1),
    ([1, 2], 0),
    ([2, 1], 1),
    ([-1, -2, -3], 2),
    ([-3, -2, -1], 1),
    ([1, 2, 3, 4], 1),
    ([5, -5, 5, -5], 3),
    ([1] * 100000, 50000),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = waysToSplitArray(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")