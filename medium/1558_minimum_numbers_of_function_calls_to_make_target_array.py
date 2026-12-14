def minOperations(nums):
    ops = 0

    while nums:
        temp = []

        for i in range(len(nums)):
            if nums[i] == 0:
                continue

            if nums[i] % 2 != 0:
                ops += 1

                num = nums[i] - 1
                if num > 0:
                    temp.append(nums[i] - 1)
            else:
                temp.append(nums[i])

        if temp:
            ops += 1

        for i in range(len(temp)):
            temp[i] = temp[i] // 2

        nums = temp

    return ops


tests = [
    ([1,5], 5),
    ([2,2], 3),
    ([4,2,5], 6),
    ([0,0,0], 0),
    ([1,1,1], 3),
    ([8], 4),
    ([7], 5),
    ([8,8,8], 6),
    ([1,2,4,8], 7),
    ([3,3,3], 7),
    ([0,8,0], 4),
    ([16,15], 9),
    ([10,10], 7),
]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = minOperations(nums)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")