def findFarmland(land):
    output = []
    rows = len(land)
    cols = len(land[0])
    row = 0
    col = 0

    seen = set()

    while row < rows:
        col = 0
        while col < cols:
            if land[row][col] == 0:
                col += 1
                continue

            if (row, col) in seen:
                col += 1
                continue
            
            coordinates = [row,col,row,col]

            seen.add((row, col))

            while col + 1 < cols and land[row][col + 1] == 1:
                coordinates[3] = col + 1
                col += 1

            while row + 1 < rows and land[row + 1][coordinates[3]] == 1:
                coordinates[2] = row + 1
                row += 1

            for i in range(coordinates[0], coordinates[2] + 1):
                for j in range(coordinates[1], coordinates[3] + 1):
                    seen.add((i, j))

            output.append(coordinates)

            row = coordinates[0]
            col += 1

        row += 1

    return output


tests = [
    ([[1,0,0],[0,1,1],[0,1,1]],
     [[0,0,0,0],[1,1,2,2]]),

    ([[1,1],[1,1]],
     [[0,0,1,1]]),

    ([[0]], []),

    ([[1]], [[0,0,0,0]]),

    ([[1,0,1,1]],
     [[0,0,0,0],[0,2,0,3]]),

    ([[1],[1],[0],[1]],
     [[0,0,1,0],[3,0,3,0]]),

    ([[1,1,0,1],
      [1,1,0,1],
      [0,0,0,1],
      [1,1,0,0]],
     [[0,0,1,1],[0,3,2,3],[3,0,3,1]]),

    ([[0,0],[0,0]], []),

    ([[1,0],[0,1]],
     [[0,0,0,0],[1,1,1,1]]),
]

passed = 0

for i, (land, expected) in enumerate(tests, 1):
    result = findFarmland(land)
    success = sorted(result) == sorted(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")