def getAverages(nums, k):
    n = len(nums)
    avg = [-1] * n

    l = 0
    cur_sum = 0

    for r in range((2 * k) + 1):
        if r == n:
            return avg

        cur_sum += nums[r]

    for i in range(k, n - k):
        avg[i] = cur_sum // ((2 * k) + 1)
        cur_sum -= nums[l]
        l += 1
        r += 1

        if r < n:
            cur_sum += nums[r]
        
    return avg


tests = [
    ([7,4,3,9,1,8,5,2,6], 3, [-1,-1,-1,5,4,4,-1,-1,-1]),
    ([100000], 0, [100000]),
    ([8], 1, [-1]),
    ([1,2,3,4,5], 1, [-1,2,3,4,-1]),
    ([1,2,3,4,5], 2, [-1,-1,3,-1,-1]),
    ([2,8], 1, [-1,-1]),
    ([0,0,0,0], 1, [-1,0,0,-1]),
    ([1,2,8,9], 1, [-1,3,6,-1]),
    ([5,3,8,2], 0, [5,3,8,2]),
    ([10,10,10,10,10], 1, [-1,10,10,10,-1]),
]

passed = 0

for i, (nums, k, expected) in enumerate(tests, 1):
    result = getAverages(nums, k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")