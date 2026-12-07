def canVisitAllRooms(rooms):
    to_visit = set()

    for i in range(len(rooms)):
        to_visit.add(i)

    stack = {0}

    while stack and to_visit:
        key = stack.pop()
        to_visit.remove(key)
        keys = set(rooms[key])

        for k in keys:
            if k in to_visit:
                stack.add(k)
        
    return not to_visit


tests = [
    ([[1], [2], [3], []], True),
    ([[1, 3], [3, 0, 1], [2], [0]], False),
    ([[1], []], True),
    ([[], []], False),
    ([[1], [0]], True),
    ([[1], [2], [0], []], False),
    ([[1, 2, 3], [], [], []], True),
    ([[1], [2], [3], [0]], True),
    ([[1, 2], [3], [3], [4], []], True),
    ([[1], [0], [3], [2]], False),
]

passed = 0

for i, (rooms, expected) in enumerate(tests, 1):
    result = canVisitAllRooms(rooms)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")