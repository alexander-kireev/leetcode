from math import inf
def coinChange(coins, amount):
    dp = [inf] * (amount + 1)
    dp[0] = 0
    
    for a in range(1, amount + 1):

        for c in coins:
            needed = a - c

            if needed < 0:
                continue

            dp[a] = min(dp[a], dp[needed] + 1)

    if dp[-1] == inf:
        return -1

    return dp[-1]
    

tests = [
    ([1, 2, 5], 11, 3),
    ([2], 3, -1),
    ([1], 0, 0),
    ([1], 7, 7),
    ([2], 4, 2),
    ([1, 3, 4], 6, 2),
    ([2, 5, 10], 3, -1),
    ([2, 5, 10], 27, 4),
    ([3, 7], 14, 2),
    ([5, 10], 4, -1),
    ([1, 2, 5], 100, 20),
    ([186, 419, 83, 408], 6249, 20),
    ([1, 5, 10, 25], 63, 6),
]

passed = 0

for i, (coins, amount, expected) in enumerate(tests, 1):
    result = coinChange(coins.copy(), amount)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Coins:    {coins}")
    print(f"  Amount:   {amount}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")