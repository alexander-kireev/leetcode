def eraseOverlapIntervals(intervals):
    intervals.sort()
    remove = 0
    prev = intervals[0]

    for interval in intervals[1:]:

        # is there overlap?
        if interval[0] < prev[1]:
            remove += 1

            # prev is worse than cur, discard prev and take cur
            if prev[1] > interval[1]:
                prev = interval
        else:
            prev = interval
  
    return remove


tests = [
    ([[0,2],[1,3],[2,4],[3,5],[4,6]], 2),
    ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
    ([[1, 2], [1, 2], [1, 2]], 2),
    ([[1, 2], [2, 3]], 0),
    ([[1, 2]], 0),
    ([[1, 10], [2, 3], [3, 4], [4, 5]], 1),
    ([[1, 3], [2, 4], [3, 5]], 1),
    ([[1, 5], [2, 6], [3, 7], [4, 8]], 3),
    ([[-5, -3], [-3, -1], [-1, 1]], 0),
    ([[3, 4], [1, 2], [2, 3]], 0),
    ([[1, 100], [2, 3], [4, 5], [6, 7]], 1),
    ([[1, 4], [2, 3], [3, 4]], 1),
    ([[1, 10], [2, 9], [3, 8]], 2),
    ([[1, 3], [2, 3], [3, 4]], 1),
    ([[i, i + 1] for i in range(1000)], 0),
]

passed = 0

for i, (intervals, expected) in enumerate(tests, 1):
    result = eraseOverlapIntervals(
        [interval.copy() for interval in intervals]
    )
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {intervals[:20]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")