def solve(board):
    seen = set()

    rows = len(board)
    cols = len(board[0])

    for row in range(rows):
        for col in range(cols):
            if (row, col) not in seen and board[row][col] == "O":
                region = [[row, col]]
                removed_from_region = []
                
                has_edge = False

                while region:
                    x, y = region.pop()
                    removed_from_region.append([x, y])

                    if x == 0 or x == rows - 1 or y == 0 or y == cols - 1 and not has_edge:
                        has_edge = True

                    neighbours = [
                        [x, y - 1],
                        [x + 1, y],
                        [x, y + 1],
                        [x - 1, y]
                    ]

                    for xn, yn in neighbours:
                        if ((xn, yn) not in seen and
                            0 <= xn < rows and
                            0 <= yn < cols and
                            board[xn][yn] == "O"):
                            region.append([xn, yn])
                            seen.add((xn, yn))
                    
                    seen.add((x, y))
                
                if not has_edge:
                    for xn, yn in removed_from_region:
                        board[xn][yn] = "X"
        


tests = [
    (
        ["XXXX", "XOOX", "XXOX", "XOXX"],
        ["XXXX", "XXXX", "XXXX", "XOXX"]
    ),
    (
        ["X"],
        ["X"]
    ),
    (
        ["O"],
        ["O"]
    ),
    (
        ["OOO", "OOO", "OOO"],
        ["OOO", "OOO", "OOO"]
    ),
    (
        ["XXX", "XOX", "XXX"],
        ["XXX", "XXX", "XXX"]
    ),
    (
        ["XOXX", "XOOX", "XXOX", "XXXX"],
        ["XOXX", "XOOX", "XXOX", "XXXX"]
    ),
    (
        ["OXXXX", "XOOXX", "XXOXX", "XXXXO"],
        ["OXXXX", "XXXXX", "XXXXX", "XXXXO"]
    ),
    (
        ["OOOOO"],
        ["OOOOO"]
    ),
    (
        ["O", "X", "O"],
        ["O", "X", "O"]
    ),
]

passed = 0

for i, (initial, expected) in enumerate(tests, 1):
    board = [list(row) for row in initial]
    expected = [list(row) for row in expected]

    solve(board)

    success = board == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {board}")
    print()

print(f"Passed: {passed}/{len(tests)}")