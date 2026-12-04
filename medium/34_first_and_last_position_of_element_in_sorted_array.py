def searchRange(nums, target):
    output = [-1, -1]

    l = 0
    r = len(nums) - 1

    while l < r:
        mid = (l + r) // 2

        if nums[mid] < target:
            l = mid + 1
        elif nums[mid] > target:
            r = mid - 1
        else:
            r = mid

    if 0 <= l < len(nums) and nums[l] == target:
        output[0] = l
    
    l = 0
    r = len(nums) - 1

    while l < r:
        mid = (l + r + 1) // 2

        if nums[mid] < target:
            l = mid + 1
        elif nums[mid] > target:
            r = mid - 1
        else:
            l = mid

    if 0 <= r < len(nums) and nums[r] == target:
        output[1] = r

    return output


tests = [
    ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
    ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
    ([], 0, [-1, -1]),
    ([5], 5, [0, 0]),
    ([5], 3, [-1, -1]),
    ([5, 5], 5, [0, 1]),
    ([1, 2], 1, [0, 0]),
    ([1, 2], 2, [1, 1]),
    ([1, 1, 1, 1], 1, [0, 3]),
    ([1, 2, 3, 4, 5], 3, [2, 2]),
    ([1, 2, 3], 0, [-1, -1]),
    ([1, 2, 3], 4, [-1, -1]),
    ([1, 1, 2, 3, 4], 1, [0, 1]),
    ([1, 2, 3, 4, 4], 4, [3, 4]),
    ([-5, -3, -3, -3, 0], -3, [1, 3]),
]

passed = 0

for i, (nums, target, expected) in enumerate(tests, 1):
    result = searchRange(nums.copy(), target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}, target={target}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")