def minSteps(s, t):
    t_map = dict()

    for c in t:
        t_map[c] = t_map.get(c, 0) + 1

    replace = 0

    for c in s:
        if c not in t_map or t_map[c] == 0:
            replace += 1
        else:
            t_map[c] -= 1

    return replace


tests = [
    ("bab", "aba", 1),
    ("leetcode", "practice", 5),
    ("anagram", "mangaar", 0),
    ("a", "b", 1),
    ("a", "a", 0),
    ("aaaa", "bbbb", 4),
    ("aabb", "bbaa", 0),
    ("aabbcc", "aaabbb", 2),
    ("abcde", "abxyz", 3),
    ("abcabc", "cbacba", 0),
    ("a" * 50000, "b" * 50000, 50000)
]

passed = 0

for i, (s, t, expected) in enumerate(tests, 1):
    result = minSteps(s, t)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")