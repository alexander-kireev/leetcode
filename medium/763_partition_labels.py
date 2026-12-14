def partitionLabels(s):
    positions = dict()

    for i, c in enumerate(s):
        if c not in positions:
            positions[c] = [i, i]

        positions[c][1] = i


    intervals = list(positions.values())
    intervals.sort(key=lambda x: (x[0], x[1]))

    output = []
    prev = None

    for i in range(len(intervals)):
        if prev is None:
            prev = [intervals[i][0], intervals[i][1]]
            continue

        if intervals[i][0] > prev[1]:
            output.append((prev[1] - prev[0]) + 1)
            prev = [intervals[i][0], intervals[i][1]]
        else:
            prev[1] = max(prev[1], intervals[i][1])

    output.append((prev[1] - prev[0]) + 1)

    return output
    # len s = 20

    # a = [0,5]
    # b = [0,7]
    # c = [3,12]
    # d = [5,16]


    pass


tests = [
    ("ababcbacadefegdehijhklij", [9,7,8]),
    ("eccbbbbdec", [10]),
    ("abcdef", [1,1,1,1,1,1]),
    ("aaaaaa", [6]),
    ("aabbcc", [2,2,2]),
    ("abac", [3,1]),
    ("abccba", [6]),
    ("a", [1]),
    ("ababcdcd", [4,4]),
    ("abcadbef", [6,1,1]),
    ("abbacddc", [4,4]),
]

passed = 0

for i, (s, expected) in enumerate(tests, 1):
    result = partitionLabels(s)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {s}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")