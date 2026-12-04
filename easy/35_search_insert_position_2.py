def searchInsert(nums, target):
    l = 0
    r = len(nums) - 1

    while l <= r:
        mid = (l + r) // 2

        if nums[mid] == target:
            return mid

        if nums[mid] < target:
            l = mid + 1
        else:
            r = mid - 1

    return l



    


tests = [
    ([1, 3, 5, 6], 5, 2),
    ([1, 3, 5, 6], 2, 1),
    ([1, 3, 5, 6], 7, 4),
    ([1, 3, 5, 6], 0, 0),
    ([1], 0, 0),
    ([1], 1, 0),
    ([1], 2, 1),
    ([-5, -2, 0, 4], -3, 1),
    ([2, 5, 8, 12, 16, 23, 38], 14, 4),
]

passed = 0

for i, (nums, target, expected) in enumerate(tests, 1):
    result = searchInsert(nums, target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}, target={target}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")