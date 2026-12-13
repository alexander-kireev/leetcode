def minAbsoluteSumDiff(nums1, nums2):
    n = len(nums1)
    diffs = [0] * n
    available = set(nums1)
    available = list(available)
    available.sort()

    for i in range(n):
        diffs[i] = abs(nums1[i] - nums2[i])

    total_diff = sum(diffs)
    min_diff = total_diff

    for i in range(n):

        l = 0
        r = len(available) - 1
        temp_min_diff = total_diff - diffs[i]
        target = nums2[i]

        while l <= r:
            mid = (l + r) // 2

            if available[mid] == target:
                min_diff = min(min_diff, temp_min_diff)
                break

            if available[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        if 0 <= r < len(available):
            min_diff = min(min_diff, temp_min_diff + abs(available[r] - target))
        if 0 <= l < len(available):
            min_diff = min(min_diff, temp_min_diff + abs(available[l] - target))

    return min_diff % (10**9 + 7)


tests = [
    ([1,7,5], [2,3,5], 3),
    ([2,4,6,8,10], [2,4,6,8,10], 0),
    ([1,10,4,4,2,7], [9,3,5,1,7,4], 20),
    ([1], [10], 9),
    ([1,2,3], [3,2,1], 2),
    ([5,5,5], [1,2,3], 9),
    ([1,10], [10,1], 9),
    ([1,2,100], [99,2,1], 99),
    ([1,5,10], [1,6,10], 1),
]

passed = 0

for i, (nums1, nums2, expected) in enumerate(tests, 1):
    result = minAbsoluteSumDiff(nums1, nums2)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")