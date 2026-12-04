def jump(nums):

    can_reach = 0
    at = 0
    n = len(nums)
    map_map = [0]

    while True:

        if len(map_map) == n:
            return map_map[-1]
        
        if at + nums[at] > can_reach:

            extra = (at + nums[at]) - can_reach
            
            for _ in range(extra):
                map_map.append(map_map[at] + 1)
                if len(map_map) == n:
                    return map_map[-1]

            can_reach = len(map_map) - 1

        at += 1




tests = [
    ([2, 3, 1, 1, 4], 2),
    ([2, 3, 0, 1, 4], 2),
    ([0], 0),
    ([1], 0),
    ([1, 0], 1),
    ([2, 0, 0], 1),
    ([1, 1, 1, 1, 1], 4),
    ([5, 0, 0, 0, 0, 0], 1),
    ([2, 1, 1, 1, 4], 3),
    ([2, 5, 0, 0], 2),
    ([3, 4, 2, 1, 2, 1], 2),
    ([1, 2, 3, 4, 5], 3),
    ([2, 0, 2, 0, 1], 2),
    ([3, 0, 0, 3, 0, 0, 1], 2),
    ([1] * 1000, 999),
    ([1000] + [0] * 999, 1),
    ([2, 2, 3, 1, 1, 1], 2),
    ([2, 2, 3, 1, 1, 1], 2) 

]

passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = jump(nums.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")