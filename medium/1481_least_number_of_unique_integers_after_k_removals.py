def findLeastNumOfUniqueInts(arr, k):
    counts = dict()

    for num in arr:
        counts[num] = counts.get(num, 0) + 1

    vals = list(counts.values())
    vals.sort(reverse=True)

    while vals and k >= vals[-1]:
        k -= vals.pop()
    
    return len(vals)


tests = [
    ([5,5,4], 1, 1),
    ([4,3,1,1,3,3,2], 3, 2),
    ([1,2,3,4], 2, 2),
    ([1,1,1,1], 3, 1),
    ([1,1,2,2,3,3], 3, 2),
    ([1,1,2,3,3,3], 3, 1),
    ([1,2,3], 0, 3),
    ([1,2,3], 3, 0),
    ([1] * 100000, 99999, 1),
]

passed = 0

for i, (arr, k, expected) in enumerate(tests, 1):
    result = findLeastNumOfUniqueInts(arr.copy(), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")