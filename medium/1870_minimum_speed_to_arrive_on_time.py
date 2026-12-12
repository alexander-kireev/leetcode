def minSpeedOnTime(dist, hour):
    r = pow(10, 9)

    if len(dist) - 1 >= hour:
        return -1

    l = 1

    while l <= r:
        speed = (l + r) // 2

        
        hours_used = 0

        for i, d in enumerate(dist):
            if i == len(dist) - 1:
                hours_used += d / speed
            else:
                hours_used += -(-d // speed)

            if hours_used > hour:
                break


        if hours_used > hour:
            l = speed + 1
        else:
            r = speed - 1

    return l


tests = [
    ([1, 3, 2], 6, 1),
    ([1, 3, 2], 2.7, 3),
    ([1, 3, 2], 1.9, -1),
    ([1], 1, 1),
    ([5], 0.5, 10),
    ([1, 1, 1], 2, -1),
    ([1, 1, 1], 2.01, 100),
    ([1, 2, 3], 3, 3),
    ([10, 10], 2, 10),
    ([100, 100, 100], 2.5, 200),
    ([1, 1, 100000], 2.01, 10000000),
]

passed = 0

for i, (dist, hour, expected) in enumerate(tests, 1):
    result = minSpeedOnTime(dist, hour)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {dist}, hour={hour}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")