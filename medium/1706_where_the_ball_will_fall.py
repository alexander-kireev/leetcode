def findBall(grid):
    rows = len(grid)
    cols = len(grid[0])
    cur = []
    for i in range(cols):
        cur.append(i)

    def can_go_right(row, col):
        if col == cols - 1:
            return False

        if grid[row][col + 1] == -1:
            return False

        return True

    def can_go_left(row, col):
        if col == 0:
            return False

        if grid[row][col - 1] == 1:
            return False

        return True

    for row in range(rows):
        for i, c in enumerate(cur):
            if c == -1:
                continue

            # if needs to go right
            if grid[row][c] == 1:
                if can_go_right(row, c):
                    cur[i] += 1
                else:
                    cur[i] = -1
            # if needs to go left
            elif grid[row][c] == -1:
                if can_go_left(row, c):
                    cur[i] -= 1
                else:
                    cur[i] = -1

    return cur

tests = [
    (
        [
            [1, 1, 1, -1, -1],
            [1, 1, 1, -1, -1],
            [-1, -1, -1, 1, 1],
            [1, 1, 1, 1, -1],
            [-1, -1, -1, -1, -1]
        ],
        [1, -1, -1, -1, -1]
    ),
    ([[1]], [-1]),
    ([[-1]], [-1]),
    ([[1, 1, 1]], [1, 2, -1]),
    ([[-1, -1, -1]], [-1, 0, 1]),
    ([[1, -1]], [-1, -1]),
    ([[-1, 1]], [-1, -1]),
    (
        [[1, 1], [-1, -1]],
        [0, -1]
    ),
    (
        [[1, 1, 1, 1], [-1, -1, -1, -1]],
        [0, 1, 2, -1]
    ),
    (
        [[1, 1], [-1, -1]] * 50,
        [0, -1]
    ),
]

passed = 0

for i, (grid, expected) in enumerate(tests, 1):
    result = findBall(grid)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")