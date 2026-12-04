def search(nums, target):

    l = 0
    r = len(nums) - 1

    while l <= r:
        mid = (l + r) // 2

        if nums[mid] == target:
            return mid

        if nums[l] < nums[r]:

            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1

        else:

            # check if left is sorted
            if nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if target >= nums[l] or target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1


    if 0 <= l < len(nums) and nums[l] == target:
        return l

    return -1

    pass


tests = [
    ([4, 5, 6, 7, 0, 1, 2], 0, 4),
    ([4, 5, 6, 7, 0, 1, 2], 3, -1),
    ([4, 5, 6, 7, 0, 1, 2], 6, 2),
    ([1], 0, -1),
    ([1], 1, 0),
    ([1, 2], 2, 1),
    ([2, 1], 1, 1),
    ([2, 1], 2, 0),
    ([2, 1], 3, -1),
    ([1, 2, 3, 4, 5], 4, 3),
    ([1, 2, 3, 4, 5], 6, -1),
    ([5, 1, 2, 3, 4], 5, 0),
    ([2, 3, 4, 5, 1], 1, 4),
    ([6, 7, 8, 1, 2, 3, 4, 5], 8, 2),
    ([6, 7, 8, 1, 2, 3, 4, 5], 3, 5),
    ([0, 2, 4, -6, -4, -2], -4, 4),
]

passed = 0

for i, (nums, target, expected) in enumerate(tests, 1):
    result = search(nums.copy(), target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}, target={target}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")