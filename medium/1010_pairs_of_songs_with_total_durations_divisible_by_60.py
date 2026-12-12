def numPairsDivisibleBy60(time):
    times = dict()
    pairs = 0

    for t in time:
        t = t % 60

        times[t] = times.get(t, 0) + 1

    seen = set()
    for t in times:
        remainder = (60 - t) % 60
        if remainder in seen:
            continue

        if remainder in times:
            if remainder == t:
                pairs += (times[t] * (times[t] - 1)) // 2
            else:
                pairs += times[remainder] * times[t]
        
        seen.add(t)

    return pairs



    pass


tests = [
    ([30, 20, 150, 100, 40], 3),
    ([60, 60, 60], 3),
    ([30, 30, 30, 30], 6),
    ([10, 20, 30], 0),
    ([20, 40, 20, 40], 4),
    ([60, 120, 180, 240], 6),
    ([10, 50, 70, 110], 4),
    ([30], 0),
    ([59, 1, 119, 61], 4),
    ([60] * 10000, 49995000),
]

passed = 0

for i, (time, expected) in enumerate(tests, 1):
    result = numPairsDivisibleBy60(time)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")