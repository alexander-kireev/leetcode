def reductionOperations(nums):
    counts = dict()

    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    keys = list(counts.keys())
    keys.sort(reverse=True)

    ops = 0

    for i in range(1, len(keys)):
        ops += counts[keys[i - 1]]
        counts[keys[i]] += counts[keys[i - 1]]

    return ops
    


tests = [
    ([5,1,3], 3),
    ([1,1,1], 0),
    ([1,1,2,2,3], 4),
    ([1], 0),
    ([1,2], 1),
    ([1,2,3,4,5], 10),
    ([5,5,5,1], 3),
    ([1,2,2,3,3,3], 8),
    ([10,20,30,30], 5),
    ([4,3,2,1], 6),
    ([1,1,1,2,2,2], 3),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = reductionOperations(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")