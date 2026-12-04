def numIslands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "1":
                count += 1
                grid[row][col] = "0"

                land = [[row, col]]

                while land:
                    x, y = land.pop()

                    neighbours = [
                        [x, y - 1],
                        [x + 1, y],
                        [x, y + 1],
                        [x - 1, y]
                    ]

                    for xn, yn in neighbours:
                        if 0 <= xn < rows and 0 <= yn < cols and grid[xn][yn] == "1":
                            land.append([xn, yn])
                            grid[xn][yn] = "0"

    return count


tests = [
    (["11110", "11010", "11000", "00000"], 1),
    (["11000", "11000", "00100", "00011"], 3),
    (["0"], 0),
    (["1"], 1),
    (["000", "000", "000"], 0),
    (["111", "111", "111"], 1),
    (["101", "010", "101"], 5),
    (["10101"], 3),
    (["1", "0", "1", "0", "1"], 3),
    (["111", "101", "111"], 1),
    (["1001", "0000", "1001"], 4),
    (["1100", "0110", "0011"], 1),
    (["1" * 100 for _ in range(100)], 1),
]

passed = 0

for i, (rows, expected) in enumerate(tests, 1):
    grid = [list(row) for row in rows]

    result = numIslands(grid)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Grid:     {rows[:10]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")