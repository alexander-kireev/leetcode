def checkIfCanBreak(s1, s2):
    n = len(s1)
    s1 = list(s1)
    s1.sort()
    s2 = list(s2)
    s2.sort()

    smaller = True

    for i in range(n):
        if s1[i] == s2[i]:
            continue

        if s1[i] > s2[i]:
            smaller = False
            break

    if smaller:
        return True

    larger = True

    for i in range(n):
        if s1[i] == s2[i]:
            continue

        if s1[i] < s2[i]:
            larger = False
            break

    return larger

tests = [
    ("abc", "xya", True),
    ("abe", "acd", False),
    ("abc", "bcd", True),
    ("abc", "cba", True),
    ("a", "z", True),
    ("z", "a", True),
    ("aaa", "bbb", True),
    ("aaz", "bby", False),
    ("az", "by", False),
    ("abc", "abc", True),
    ("leetcodee", "interview", True),
    ("a" * 100000, "z" * 100000, True)
]

passed = 0

for i, (s1, s2, expected) in enumerate(tests, 1):
    result = checkIfCanBreak(s1, s2)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")