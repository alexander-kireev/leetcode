def findMinArrowShots(points):
    points.sort()
    arrows = 1
    prev = points[0][1]

    for i in range(1, len(points)):

        if points[i][0] <= prev:
            prev = min(prev, points[i][1])
            continue

        arrows += 1
        prev = points[i][1]

    return arrows


tests = [
    ([[10, 16], [2, 8], [1, 6], [7, 12]], 2),
    ([[1, 2], [3, 4], [5, 6], [7, 8]], 4),
    ([[1, 2], [2, 3], [3, 4], [4, 5]], 2),
    ([[1, 2]], 1),
    ([[1, 2], [1, 2], [1, 2]], 1),
    ([[1, 10], [2, 3], [4, 5], [6, 7]], 3),
    ([[1, 10], [2, 9], [3, 8]], 1),
    ([[1, 3], [2, 4], [3, 5]], 1),
    ([[1, 2], [2, 3]], 1),
    ([[-5, -3], [-3, -1], [-1, 1]], 2),
    ([[1, 5], [2, 6], [6, 10]], 2),
    ([[-2147483648, 0], [0, 2147483647]], 1),
    ([[i * 2, i * 2 + 1] for i in range(1000)], 1000),
]

passed = 0

for i, (points, expected) in enumerate(tests, 1):
    result = findMinArrowShots(
        [point.copy() for point in points]
    )
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {points[:20]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")