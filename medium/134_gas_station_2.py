def canCompleteCircuit(gas, cost):
    res = [0] * len(gas)

    for i in range(len(gas)):
        res[i] = gas[i] - cost[i]

    l = 0
    r = 0

    while l < len(gas):
        cur_gas = res[l]
        r = l + 1

        if r >= len(gas):
             r = 0

        while cur_gas >= 0 and l != r:
            cur_gas += res[r]

            r += 1

            if r >= len(gas):
                r = 0

        if l == r and cur_gas >= 0:
            return l

        if r > l:
            l = r
        else:
            return -1

    return -1


tests = [
    ([4, 5, 2, 6, 5, 3], [3, 2, 7, 3, 2, 9], -1),
    ([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], 3),
    ([2, 3, 4], [3, 4, 3], -1),
    ([5], [4], 0),
    ([4], [5], -1),
    ([5], [5], 0),
    ([0], [0], 0),
    ([0, 5], [5, 0], 1),
    ([5, 0], [0, 5], 0),
    ([1, 2, 3], [2, 2, 2], 1),
    ([2, 0, 0, 0], [0, 0, 1, 1], 0),
    ([0, 0, 0, 10], [1, 1, 1, 7], 3),
    ([3, 1, 1], [1, 2, 2], 0),
    
    ([1] * 999 + [1000], [2] * 999 + [1], 999),
]

passed = 0

for i, (gas, cost, expected) in enumerate(tests, 1):
    result = canCompleteCircuit(gas.copy(), cost.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Gas:      {gas[:20]}")
    print(f"  Cost:     {cost[:20]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")