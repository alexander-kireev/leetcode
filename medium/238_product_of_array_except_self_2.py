def productExceptSelf(nums):
    n = len(nums)

    prefix = [1] * n

    for i in range(1, n):
        prefix[i] = prefix[i - 1] * nums[i - 1]

    t = nums[-1]

    for i in range(n - 2, -1, -1):
        prefix[i] = prefix[i] * t
        t = t * nums[i]

    return prefix


tests = [
    ([1, 2, 3, 4], [24, 12, 8, 6]),
    ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ([0, 0, 2, 3], [0, 0, 0, 0]),
    ([2, 3], [3, 2]),
    ([-2, -3, -4], [12, 8, 6]),
    ([1, 1, 1, 1], [1, 1, 1, 1]),
    ([2, 2, 2, 2], [8, 8, 8, 8]),
    ([0, 5], [5, 0]),
    ([0, 0], [0, 0]),
    ([-1, 2, -3, 4], [-24, 12, -8, 6]),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = productExceptSelf(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")