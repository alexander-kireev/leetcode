def maximumBags(capacity, rocks, additionalRocks):
    diff = []

    for i in range(len(capacity)):
        d = capacity[i] - rocks[i]
        diff.append(d)

    diff.sort()
    full = 0

    for d in diff:

        if d == 0:
            full += 1
            continue

        if additionalRocks < d:
            return full

        additionalRocks -= d

        full += 1

    return full


tests = [
    ([2, 3, 4, 5], [1, 2, 4, 4], 2, 3),
    ([10, 2, 2], [2, 2, 0], 100, 3),
    ([5], [3], 1, 0),
    ([5], [3], 2, 1),
    ([3, 4, 5], [3, 4, 5], 1, 3),
    ([5, 5, 5], [1, 2, 3], 5, 2),
    ([10, 10, 10], [1, 1, 9], 2, 1),
    ([8, 4, 6, 10], [5, 3, 4, 6], 6, 3),
    ([100, 2, 3], [1, 1, 2], 2, 2),
]

passed = 0

for i, (capacity, rocks, extra, expected) in enumerate(tests, 1):
    result = maximumBags(capacity, rocks, extra)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")