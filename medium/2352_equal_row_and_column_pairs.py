def equalPairs(grid):
    rows = dict()
    cols = dict()
    r = len(grid)
    c = len(grid[0])

    # rows
    for row in range(r):
        for col in range(c):
            grid[row][col] = str(grid[row][col])

        s = ".".join(grid[row])
        rows[s] = rows.get(s, 0) + 1

    # cols
    for col in range(c):
        s = []
        for row in range(r):
            s.append(grid[row][col])
        s = ".".join(s)
        cols[s] = cols.get(s, 0) + 1

    pairs = 0

    for row, count in rows.items():
        pairs += count * cols.get(row, 0)

    return pairs

tests = [
    ([[3, 2, 1], [1, 7, 6], [2, 7, 7]], 1),
    ([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]], 3),
    ([[1]], 1),
    ([[1, 1], [1, 1]], 4),
    ([[1, 2], [3, 4]], 0),
    ([[1, 2], [2, 1]], 2),
    ([[1, 2, 3], [2, 3, 1], [3, 1, 2]], 3),
    ([[1, 2, 1], [1, 2, 1], [1, 2, 1]], 0),
    ([[7] * 200 for _ in range(200)], 40000)
]

passed = 0

for i, (grid, expected) in enumerate(tests, 1):
    result = equalPairs(grid)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")