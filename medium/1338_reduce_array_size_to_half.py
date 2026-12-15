def minSetSize(arr):
    n = len(arr)
    cur_len = n
    counts = dict()
    removed = 0

    for num in arr:
        counts[num] = counts.get(num, 0) + 1

    vals = list(counts.values())
    vals.sort()

    while cur_len > n // 2:
        count = vals.pop()
        removed += 1
        cur_len -= count

    return removed


tests = [
    ([3,3,3,3,5,5,5,2,2,7], 2),
    ([7,7,7,7,7,7], 1),
    ([1,2,3,4], 2),
    ([1,1,2,2,3,3], 2),
    ([1,1,1,2,3,4], 1),
    ([1,2], 1),
    ([1,1,2,3,4,5,6,7], 3),
    ([1,1,1,2,2,3,3,4,5,6], 2),
    (list(range(100000)), 50000),
]

passed = 0

for i, (arr, expected) in enumerate(tests, 1):
    result = minSetSize(arr.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")