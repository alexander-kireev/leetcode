def pivotArray(nums, pivot):
    before = []
    after = []
    mid = []

    for num in nums:
        if num < pivot:
            before.append(num)
        elif num > pivot:
            after.append(num)
        else:
            mid.append(num)

    return before + mid + after


tests = [
    ([9, 12, 5, 10, 14, 3, 10], 10, [9, 5, 3, 10, 10, 12, 14]),
    ([-3, 4, 3, 2], 2, [-3, 2, 4, 3]),
    ([5], 5, [5]),
    ([3, 3, 3], 3, [3, 3, 3]),
    ([5, 4, 3, 2, 1], 3, [2, 1, 3, 5, 4]),
    ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4, 5]),
    ([4, 3, 2, 1], 4, [3, 2, 1, 4]),
    ([2, -1, 2, -5, 7, 2], 2, [-1, -5, 2, 2, 2, 7]),
    ([3, 1, 2] * 30000, 2, [1] * 30000 + [2] * 30000 + [3] * 30000)
]

passed = 0

for i, (nums, pivot, expected) in enumerate(tests, 1):
    result = pivotArray(nums.copy(), pivot)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {str(expected)[:150]}")
    print(f"  Actual:   {str(result)[:150]}")
    print()

print(f"Passed: {passed}/{len(tests)}")