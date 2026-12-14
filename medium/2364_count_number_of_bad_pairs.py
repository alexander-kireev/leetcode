def countBadPairs(nums):
    n = len(nums)
    bad_pairs = (n * (n - 1)) // 2

    counts = dict()

    for i, num in enumerate(nums):
        x = num - i
        counts[x] = counts.get(x, 0) + 1

    for num in counts:
        n = counts[num]

        bad_pairs -= (n * (n - 1)) // 2

    return bad_pairs  


tests = [
    ([4,1,3,3], 5),
    ([1,2,3,4,5], 0),
    ([1], 0),
    ([1,1,1,1], 6),
    ([5,4,3,2,1], 10),
    ([1,3,3,5], 4),
    ([10,11,12,13], 0),
    ([1,2,1,2], 4),
    ([1] * 100000, 4999950000),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = countBadPairs(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums[:20]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")