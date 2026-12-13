def minCost(colors, neededTime):
    time = 0
    prev = 0

    for cur in range(1, len(colors)):
        if colors[cur] == colors[prev]:

            if neededTime[cur] > neededTime[prev]:
                time += neededTime[prev]
                prev = cur
            else:
                time += neededTime[cur]

        else:
            prev = cur

    return time


tests = [
    ("abaac", [1,2,3,4,5], 3),
    ("abc", [1,2,3], 0),
    ("aabaa", [1,2,3,4,1], 2),
    ("a", [5], 0),
    ("aa", [3,7], 3),
    ("aaaa", [4,2,8,3], 9),
    ("ababab", [1,2,3,4,5,6], 0),
    ("aaabbb", [1,3,2,4,6,5], 12),
    ("aabbcc", [1,2,3,4,5,6], 9),
    ("aaaaa", [10,1,1,1,1], 4),
    ("abbba", [1,5,2,3,9], 5),
]

passed = 0

for i, (colors, neededTime, expected) in enumerate(tests, 1):
    result = minCost(colors, neededTime)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")