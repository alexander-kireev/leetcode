def maxOperations(nums, k):
    ops = 0
    counts = dict()

    for num in nums:
        pair = k - num

        count = counts.get(pair, 0)

        if count > 0:
            ops += 1
            counts[pair] -= 1
        else:
            counts[num] = counts.get(num, 0) + 1

    return ops


tests = [
    ([1, 2, 3, 4], 5, 2),
    ([3, 1, 3, 4, 3], 6, 1),
    ([2, 2, 2, 2], 4, 2),
    ([1, 1, 1], 2, 1),
    ([1, 2, 3], 10, 0),
    ([1], 2, 0),
    ([1, 4, 2, 3, 3, 2], 5, 3),
    ([1, 1, 2, 2, 2], 3, 2),
    ([5, 5, 5, 5, 5], 10, 2),
    ([1, 2] * 50000, 3, 50000),
]

passed = 0

for i, (nums, k, expected) in enumerate(tests, 1):
    result = maxOperations(nums.copy(), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")