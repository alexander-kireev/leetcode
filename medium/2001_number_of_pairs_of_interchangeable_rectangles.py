def interchangeableRectangles(rectangles):
    pairs = 0

    ratios = dict()

    for a, b in rectangles:
        ratio = a / b
        ratios[ratio] = ratios.get(ratio, 0) + 1


    for ratio in ratios:
        n = ratios[ratio]
        pairs += (n * (n - 1)) // 2

    return pairs


tests = [
    ([[4,8],[3,6],[10,20],[15,30]], 6),
    ([[4,5],[7,8]], 0),
    ([[1,2],[2,4],[3,6]], 3),
    ([[1,2],[2,1],[3,6],[6,3]], 2),
    ([[1,1],[2,2],[3,3],[4,4],[5,5]], 10),
    ([[1,2]], 0),
    ([[2,4],[2,4],[2,4]], 3),
    ([[1,3],[2,6],[1,2],[2,4],[3,6]], 4),
    ([[1,2]] * 100000, 4999950000),
]

passed = 0

for i, (rectangles, expected) in enumerate(tests, 1):
    result = interchangeableRectangles(rectangles)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")