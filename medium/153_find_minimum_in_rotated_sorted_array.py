def findMin(nums):

    l = 0
    r = len(nums) - 1

    while l < r:

        mid = (l + r) // 2
        
        if nums[mid] > nums[r]:
            l = mid + 1
        else:
            r = mid
        
    return nums[l]





tests = [
    ([3, 4, 5, 1, 2], 1),
    ([4, 5, 6, 7, 0, 1, 2], 0),
    ([11, 13, 15, 17], 11),
    ([1], 1),
    ([1, 2], 1),
    ([2, 1], 1),
    ([3, 1, 2], 1),
    ([2, 3, 1], 1),
    ([2, 3, 4, 5, 1], 1),
    ([5, 1, 2, 3, 4], 1),
    ([1, 2, 3, 4, 5], 1),
    ([0, 2, 4, -6, -4, -2], -6),
    ([8, 10, 12, 14, 2, 4, 6], 2),
    ([7, 8, 9, 10, 11, 12, 1], 1),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = findMin(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")