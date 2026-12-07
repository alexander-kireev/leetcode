def numberOfSubarrays(nums, k):
    pass


tests = [
    ([1, 1, 2, 1, 1], 3, 2),
    ([2, 4, 6], 1, 0),
    ([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2, 16),
    ([1], 1, 1),
    ([2], 1, 0),
    ([1, 1, 1, 1], 2, 3),
    ([2, 1, 2], 1, 4),
    ([2, 2, 1, 2, 2], 1, 9),
    ([1, 2, 1, 2, 1], 2, 4),
    ([1] * 50000, 1, 50000),
]

passed = 0

for i, (nums, k, expected) in enumerate(tests, 1):
    result = numberOfSubarrays(nums.copy(), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")