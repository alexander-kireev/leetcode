def maxProfit(prices):
    profit = 0
    holding = None

    for p in prices:
        if holding is None:
            holding = p
            continue

        if p > holding:
            profit += p - holding
        holding = p

    return profit


tests = [
    ([7, 1, 5, 3, 6, 4], 7),
    ([1, 2, 3, 4, 5], 4),
    ([7, 6, 4, 3, 1], 0),
    ([1], 0),
    ([1, 2], 1),
    ([2, 1], 0),
    ([5, 5, 5, 5], 0),
    ([1, 5, 1, 5, 1, 5], 12),
    ([1, 2, 3, 2, 5, 1, 6], 10),
    ([3, 3, 5, 0, 0, 3, 1, 4], 8),
    ([2, 4, 1, 7, 5, 9], 12),
    ([0, 10000, 0, 10000], 20000),
    ([1, 3, 2, 4], 4),
    ([5, 4, 3, 2, 10], 8),
]

passed = 0

for i, (prices, expected) in enumerate(tests, 1):
    result = maxProfit(prices.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Prices:   {prices}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")