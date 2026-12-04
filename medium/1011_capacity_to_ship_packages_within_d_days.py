def shipWithinDays(weights, days):
    l = 1
    r = sum(weights)
    n = len(weights)

    while l <= r:
        mid = (l + r) // 2

        available_days = days

        day = 0
        
        while available_days > 0 and day < n:
            weight_allowance = mid

            while day < n and weight_allowance >= weights[day]:
                weight_allowance -= weights[day]
                day += 1

            available_days -= 1


        if day < n:
            l = mid + 1
        else:
            r = mid - 1

    return l


tests = [
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 15),
    ([3, 2, 2, 4, 1, 4], 3, 6),
    ([1, 2, 3, 1, 1], 4, 3),
    ([5], 1, 5),
    ([1, 2, 3, 4, 5], 1, 15),
    ([1, 2, 3, 4, 5], 5, 5),
    ([10, 10, 10, 10], 2, 20),
    ([10, 10, 10, 10], 3, 20),
    ([1, 1, 1, 1, 1], 2, 3),
    ([10, 1, 1, 1, 10], 2, 12),
    ([100, 1, 1, 1], 2, 100),
    ([5, 5, 5, 5, 5], 3, 10),
    ([7, 2, 5, 10, 8], 2, 18),
    ([500] * 100, 10, 5000),
]

passed = 0

for i, (weights, days, expected) in enumerate(tests, 1):
    result = shipWithinDays(weights.copy(), days)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Weights:  {weights}")
    print(f"  Days:     {days}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")