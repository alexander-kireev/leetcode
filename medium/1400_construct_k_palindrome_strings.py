def canConstruct(s, k):
    if k > len(s):
        return False
    
    chars = dict()

    for c in s:
        chars[c] = chars.get(c, 0) + 1

    remaining = 0

    for count in chars.values():
        
        if count % 2 != 0:
            remaining += 1

    return remaining <= k


tests = [
    ("annabelle", 2, True),
    ("leetcode", 3, False),
    ("true", 4, True),
    ("aabb", 1, True),
    ("aabb", 3, True),
    ("abc", 2, False),
    ("abc", 3, True),
    ("a", 2, False),
    ("aaaa", 4, True),
    ("aaaa", 5, False),
    ("aabbc", 1, True),
    ("aabbcd", 1, False),
    ("aabbcd", 2, True),
    ("ab" * 50000, 1, True)
]

passed = 0

for i, (s, k, expected) in enumerate(tests, 1):
    result = canConstruct(s, k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")