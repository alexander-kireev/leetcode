def rob(nums):
    prev = 0
    prev_prev = 0

    if len(nums) == 1:
        return nums[0]

    for num in nums[:-1]:
        temp = max(prev, prev_prev + num)
        prev_prev = prev
        prev = temp

    best = prev

    prev = 0
    prev_prev = 0

    for num in nums[1:]:
        temp = max(prev, prev_prev + num)
        prev_prev = prev
        prev = temp

    return max(best, prev)


tests = [
    ([2, 3, 2], 3),
    ([1, 2, 3, 1], 4),
    ([1, 2, 3], 3),
    ([5], 5),
    ([2, 5], 5),
    ([0, 0, 0], 0),
    ([5, 5, 5, 5], 10),
    ([10, 1, 1, 10], 11),
    ([1, 100, 1, 1, 100, 1], 200),
    ([200, 3, 140, 20, 10], 340),
    ([6, 6, 4, 8, 4, 3, 3, 10], 27),
    ([1] * 99, 49),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = rob(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")