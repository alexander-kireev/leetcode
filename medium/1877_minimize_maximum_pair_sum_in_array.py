def minPairSum(nums):
    nums.sort()
    max_sum = 0

    l = 0
    r = len(nums) - 1

    while l < r:
        max_sum = max(max_sum, nums[l] + nums[r])
        l += 1
        r -= 1

    return max_sum


tests = [
    ([3, 5, 2, 3], 7),
    ([3, 5, 4, 2, 4, 6], 8),
    ([1, 2], 3),
    ([1, 2, 3, 4], 5),
    ([1, 1, 1, 1], 2),
    ([1, 1, 9, 9], 10),
    ([1, 2, 3, 100], 101),
    ([10, 20, 30, 40, 50, 60], 70),
    ([1, 5, 5, 5], 10),
    ([1, 2, 2, 3, 7, 10], 11),
    ([100000, 100000], 200000),
    (list(range(1, 10001)), 10001),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = minPairSum(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")