def search(nums, target):
    l = 0
    r = len(nums) - 1

    while l <= r:

        mid = (l + r) // 2

        if nums[mid] == target:
            return True

        if nums[l] == nums[mid] == nums[r]:
            l += 1
            r -= 1
            continue

        # check if left is sorted
        if nums[l] <= nums[mid]:
            if nums[l] <= target <= nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        else:
            if nums[mid] <= target <= nums[r]:
                l = mid + 1
            else:
                r = mid - 1
            
    return False


tests = [
    ([2, 5, 6, 0, 0, 1, 2], 0, True),
    ([2, 5, 6, 0, 0, 1, 2], 3, False),
    ([1], 1, True),
    ([1], 0, False),
    ([1, 1], 1, True),
    ([1, 1], 2, False),
    ([1, 3, 1, 1, 1], 3, True),
    ([1, 1, 1, 3, 1], 3, True),
    ([3, 1, 1], 3, True),
    ([1, 1, 3], 3, True),
    ([1, 1, 1, 1, 1], 2, False),
    ([1, 1, 1, 1, 1], 1, True),
    ([3, 3, 1, 2, 3], 2, True),
    ([3, 3, 1, 2, 3], 4, False),
    ([1, 2, 2, 2, 3], 3, True),
    ([2, 2, 3, 4, 1, 2], 1, True),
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