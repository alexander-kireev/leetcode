def canArrange(arr, k):
    counts = dict()

    for num in arr:
        num = num % k

        counts[num] = counts.get(num, 0) + 1

    for num in counts:
        remainder = k - num

        if num == 0:
            if counts[0] % 2 != 0:
                return False
            continue

        if remainder not in counts or counts[remainder] != counts[num]:
            return False

    return True



tests = [
    # ([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5, True),
    # ([1, 2, 3, 4, 5, 6], 7, True),
    # ([1, 2, 3, 4, 5, 6], 10, False),
    ([-1, 1, -2, 2, -3, 3], 3, True),
    ([5, 10, 15, 20], 5, True),
    ([5, 1], 5, False),
    ([2, 2, 2, 2], 4, True),
    ([2, 2, 2, 4], 4, False),
    ([0, 0, 1, 4], 5, True),
    ([1, 1, 1, 4], 5, False),
    ([-1, -4, 1, 4], 5, True),
    ([1, 2, 3, 4], 1, True),
    ([1, 4] * 50000, 5, True),
]

passed = 0

for i, (arr, k, expected) in enumerate(tests, 1):
    result = canArrange(arr.copy(), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")