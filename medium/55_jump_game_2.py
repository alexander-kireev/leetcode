def canJump(nums):
    can_reach = nums[0]
    at = 0

    while at < len(nums) - 1 and can_reach >= at:
        can_reach = max(can_reach, at + nums[at])
        at += 1

    return can_reach >= len(nums) - 1


tests = [
    ([2, 3, 1, 1, 4], True),
    ([3, 2, 1, 0, 4], False),
    ([0], True),
    ([1], True),
    ([0, 1], False),
    ([1, 0], True),
    ([2, 0, 0], True),
    ([1, 0, 1], False),
    ([2, 0, 1, 0], True),
    ([1, 1, 1, 1, 0], True),
    ([1, 1, 0, 1, 0], False),
    ([5, 0, 0, 0, 0, 0], True),
    ([4, 0, 0, 0, 0, 0], False),
    ([2, 5, 0, 0], True),
    ([2, 0, 0, 1], False),
    ([1] * 1000, True),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = canJump(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")