def maxFrequency(nums, k):
    max_freq = 0
    nums.sort()

    l = 0
    total = 0

    for r in range(len(nums)):
        total += nums[r]

        cost = nums[r] * (r - l + 1) - total

        while cost > k:
            total -= nums[l]
            l += 1
            cost = nums[r] * (r - l + 1) - total

        max_freq = max(max_freq, r - l + 1)

    return max_freq

tests = [
    ([1,2,4], 5, 3),
    ([1,4,8,13], 5, 2),
    ([3,9,6], 2, 1),
    ([1], 10, 1),
    ([5,5,5], 1, 3),
    ([1,2,3,4,5], 5, 3),
    ([1,2,2,3], 3, 3),
    ([1,1,2,2,4], 2, 4),
    ([1,10,20], 100, 3),
    ([1,2,100,101,102], 3, 3),
    ([10,10,11,11,12], 3, 4),
    ([1,2,3,4], 6, 4),
]

passed = 0

for i, (nums, k, expected) in enumerate(tests, 1):
    result = maxFrequency(nums, k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")