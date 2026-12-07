def maximumUniqueSubarray(nums):
    cur_sum = 0
    max_erasure = 0
    l = 0
    counts = dict()

    for num in nums:
        counts[num] = counts.get(num, 0) + 1
        cur_sum += num

        while counts[num] > 1:
            counts[nums[l]] -= 1
            cur_sum -= nums[l]
            l += 1

        max_erasure = max(max_erasure, cur_sum)

    return max_erasure
        


tests = [
    ([4, 2, 4, 5, 6], 17),
    ([5, 2, 1, 2, 5, 2, 1, 2, 5], 8),
    ([1], 1),
    ([5, 5, 5, 5], 5),
    ([1, 2, 3, 4, 5], 15),
    ([1, 2, 3, 1, 4, 5], 15),
    ([10, 1, 2, 1, 3], 13),
    ([1, 2, 2, 3, 4, 5], 14),
    (list(range(1, 10001)), 50005000),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = maximumUniqueSubarray(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")