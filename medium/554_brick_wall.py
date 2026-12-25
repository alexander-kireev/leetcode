def leastBricks(wall: list[list[int]]) -> int:
    rows = len(wall)
    bricks = {0: 0}

    for row in range(rows):
        end_of_brick = 0

        for col in range(len(wall[row]) - 1):
            end_of_brick += wall[row][col]
            bricks[end_of_brick] = bricks.get(end_of_brick, 0) + 1

    return rows - max(bricks.values())



tests = [
    ([[1, 2, 2, 1],
      [3, 1, 2],
      [1, 3, 2],
      [2, 4],
      [3, 1, 2],
      [1, 3, 1, 1]], 2),

    ([[1], [1], [1]], 3),
    ([[1, 1], [1, 1], [1, 1]], 0),
    ([[5]], 1),
    ([[1, 2, 3]], 0),
    ([[1, 3], [2, 2], [3, 1]], 2),
    ([[2, 2], [4], [1, 1, 2]], 1),
    ([[1, 2], [3], [2, 1]], 2),
]

for i, (wall, expected) in enumerate(tests, 1):
    actual = leastBricks(wall)
    print(
        f"Test {i}: {'PASS' if actual == expected else 'FAIL'}"
        f" | Expected: {expected} | Actual: {actual}"
    )