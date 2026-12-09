def uniquePaths(m, n):
    grid = []

    for _ in range(m + 1):
        grid.append([0] * (n + 1))


    for row in range(1, m + 1):
        for col in range(1, n + 1):
            if row == 1 or col == 1:
                grid[row][col] = 1
            else:
                grid[row][col] = grid[row - 1][col] + grid[row][col - 1]

    return grid[-1][-1]



tests = [
    (3, 7, 28),
    (3, 2, 3),
    (1, 1, 1),
    (1, 10, 1),
    (10, 1, 1),
    (2, 2, 2),
    (3, 3, 6),
    (4, 4, 20),
    (5, 5, 70),
    (10, 10, 48620),
    (15, 15, 40116600),
]

passed = 0

for i, (m, n, expected) in enumerate(tests, 1):
    result = uniquePaths(m, n)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {m} x {n}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")