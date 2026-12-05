def isValidSudoku(board):
    # check rows
    for row in board:
        counts = dict()

        for c in row:
            if c == ".":
                continue
            counts[c] = counts.get(c, 0) + 1

        for v in counts.values():
            if v > 1:
                return False

    # check cols
    for i in range(9):
        col = []
        for j in range(9):
            col.append(board[j][i])

        counts = dict()
        for c in col:
            if c == ".":
                continue
            counts[c] = counts.get(c, 0) + 1

        for v in counts.values():
            if v > 1:
                return False
            
    # check squares
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            square = []
            for ii in range(3):
                for jj in range(3):
                    square.append(board[i + ii][j + jj])

            counts = dict()

            for c in square:
                if c == ".":
                    continue
                counts[c] = counts.get(c, 0) + 1

            for v in counts.values():
                if v > 1:
                    return False
    return True


valid = [
    list("53..7...."),
    list("6..195..."),
    list(".98....6."),
    list("8...6...3"),
    list("4..8.3..1"),
    list("7...2...6"),
    list(".6....28."),
    list("...419..5"),
    list("....8..79")
]

def modified(changes, board=None):
    b = [row[:] for row in (board if board is not None else valid)]
    for r, c, v in changes:
        b[r][c] = v
    return b

empty = [["."] * 9 for _ in range(9)]

tests = [
    (valid, True),
    (modified([(0, 2, "5")]), False),
    (modified([(2, 0, "5")]), False),
    (modified([(1, 1, "3")]), False),
    (empty, True),
    (modified([(0, 0, "1")], empty), True),
    (modified([(0, 0, "1"), (3, 3, "1")], empty), True),
    (modified([(0, 0, "1"), (1, 1, "1")], empty), False),
]

for i, (board, expected) in enumerate(tests, 1):
    result = isValidSudoku(board)
    print(f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
          f" | Expected: {expected} | Actual: {result}")