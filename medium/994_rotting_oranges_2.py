def orangesRotting(grid):
    fresh = set()
    rotten = []
    minutes = 0

    rows = len(grid)
    cols = len(grid[0])

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 2:
                rotten.append([row, col])
            elif grid[row][col] == 1:
                fresh.add((row, col))

    while rotten and fresh:
        next_rotten = []
        minutes += 1

        for x, y in rotten:

            neighbours = [
                [x, y - 1],
                [x + 1, y],
                [x, y + 1],
                [x - 1, y]
            ]

            for xn, yn in neighbours:
                if (xn, yn) in fresh:
                    fresh.remove((xn, yn))
                    next_rotten.append([xn, yn])

        rotten = next_rotten

    if fresh:
        return -1

    return minutes

tests = [
    ([[2, 1, 1],
      [1, 1, 0],
      [0, 1, 1]], 4),

    ([[2, 1, 1],
      [0, 1, 1],
      [1, 0, 1]], -1),

    ([[0, 2]], 0),
    ([[0]], 0),
    ([[1]], -1),
    ([[2]], 0),
    ([[1, 1, 1]], -1),
    ([[2, 1, 1, 1]], 3),
    ([[2, 1, 1, 2]], 1),
    ([[2, 0, 1]], -1),
    ([[2, 2], [2, 2]], 0),
    ([[2, 1], [1, 2]], 1),
    ([[2, 1, 1], [1, 1, 1], [1, 1, 2]], 2),
    ([[2], [1], [1], [1]], 3),
    ([[2, 1, 1, 1, 2]], 2),
    ([[2, 1, 0], [1, 0, 1], [0, 1, 2]], 1),
]

passed = 0

for i, (grid, expected) in enumerate(tests, 1):
    result = orangesRotting([row.copy() for row in grid])
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Grid:     {grid}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")