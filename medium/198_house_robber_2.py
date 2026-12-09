def rob(nums):
    prev = 0
    prev_prev = 0

    for num in nums:
        temp = max(prev, prev_prev + num)
        prev_prev = prev
        prev = temp

    return prev


tests = [
    ([1, 2, 3, 1], 4),
    ([2, 7, 9, 3, 1], 12),
    ([5], 5),
    ([2, 1], 2),
    ([1, 2], 2),
    ([2, 1, 1, 2], 4),
    ([0, 0, 0], 0),
    ([5, 5, 5, 5], 10),
    ([10, 1, 1, 10], 20),
    ([1, 100, 1, 1, 100, 1], 200),
    ([6, 7, 1, 30, 8, 2, 4], 41),
    ([1] * 100, 50),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = rob(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")