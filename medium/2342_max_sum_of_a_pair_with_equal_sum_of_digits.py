def maximumSum(nums):
    pairs = dict()
    best = -1

    for num in nums:
        sum_of_digits = 0
        str_num = str(num)

        for c in str_num:
            sum_of_digits += int(c)

        if sum_of_digits not in pairs:
            pairs[sum_of_digits] = num
        else:
            best = max(best, pairs[sum_of_digits] + num)
            pairs[sum_of_digits] = max(pairs[sum_of_digits], num)

    return best


tests = [
    ([18, 43, 36, 13, 7], 54),
    ([10, 12, 19, 14], -1),
    ([51, 42], 93),
    ([99, 99], 198),
    ([1], -1),
    ([10, 100, 1000], 1100),
    ([51, 71, 17, 42], 93),
    ([18, 81, 27, 72], 153),
    ([1, 2, 3, 4, 5], -1),
    ([999, 9999, 999], 1998),
    ([111, 21, 12, 300], 411),
    ([99] * 100000, 198),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = maximumSum(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")