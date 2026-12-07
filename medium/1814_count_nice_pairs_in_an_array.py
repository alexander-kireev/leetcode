def countNicePairs(nums):
    pairs = 0
    counts = dict()

    def rev(num):
        return int(str(num)[::-1])
    
    for num in nums:
        diff = num - rev(num)

        counts[diff] = counts.get(diff, 0) + 1

    for v in counts.values():
        if v > 1:
            pairs += (v * (v - 1)) // 2


    return pairs % (pow(10, 9) + 7)


tests = [
    # ([42, 11, 1, 97], 2),
    # ([13, 10, 35, 24, 76], 4),
    # ([1], 0),
    # ([1, 2, 3, 4], 6),
    # ([10, 10, 10], 3),
    # ([0, 0, 0], 3),
    # ([12, 23, 34, 45], 6),
    # ([10, 20, 30], 0),
    ([12, 21, 34, 43], 2),
    ([10, 20, 11, 22], 1),
    ([100, 200, 300], 0),
    ([1] * 100000, 999949972),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = countNicePairs(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")