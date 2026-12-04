def longestConsecutive(nums):
    nums_set = set(nums)
    longest = 0

    for n in nums_set:
        
        if n - 1 not in nums_set:
            length = 1
            i = 1

            while n + i in nums_set:
                i += 1
                length += 1

            longest = max(longest, length)

    return longest


tests = [
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([], 0),
    ([1], 1),
    ([1, 1, 1], 1),
    ([1, 2, 2, 3], 3),
    ([5, 4, 3, 2, 1], 5),
    ([-3, -2, -1, 0, 1], 5),
    ([10, 20, 30, 40], 1),
    ([1, 2, 3, 10, 11, 12, 13], 4),
    ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
    ([1000000000, -1000000000], 1),
    (list(range(10000)), 10000),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = longestConsecutive(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums[:20]}{'...' if len(nums) > 20 else ''}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")