from math import inf

# did not solve! revisit
def shortestPathBinaryMatrix(grid):
    return -1


tests = [
    # ([[0, 1],
    #   [1, 0]], 2),

    # ([[0, 0, 0],
    #   [1, 1, 0],
    #   [1, 1, 0]], 4),

    # ([[1, 0, 0],
    #   [1, 1, 0],
    #   [1, 1, 0]], -1),

    # ([[0]], 1),

    # ([[1]], -1),

    # ([[0, 0],
    #   [0, 1]], -1),

    # ([[0, 0, 0],
    #   [0, 0, 0],
    #   [0, 0, 0]], 3),

    # ([[0, 1, 0],
    #   [1, 1, 0],
    #   [0, 0, 0]], -1),

    ([[0, 1, 1, 1],
      [0, 1, 0, 1],
      [0, 1, 0, 1],
      [1, 0, 1, 0]], 6),

    ([[0] * 100 for _ in range(100)], 100),
]

passed = 0

for i, (grid, expected) in enumerate(tests, 1):
    result = shortestPathBinaryMatrix(grid)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")