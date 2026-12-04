def closeStrings(word1, word2):

    if word1 == word2:
        return True

    if len(word1) != len(word2):
        return False

    w1_set = set(word1)
    w2_set = set(word2)

    if w1_set != w2_set:
        return False

    w1_map = dict()
    w2_map = dict()


    for c in word1:
        w1_map[c] = w1_map.get(c, 0) + 1

    for c in word2:
        w2_map[c] = w2_map.get(c, 0) + 1
    
    w1_freq = list(w1_map.values())
    w2_freq = list(w2_map.values())

    w1_freq.sort()
    w2_freq.sort()

    if w1_freq != w2_freq:
        return False
    
    return True


tests = [
    ("abc", "bca", True),
    ("a", "aa", False),
    ("cabbba", "abbccc", True),
    ("cabbba", "aabbss", False),
    ("a", "a", True),
    ("a", "b", False),
    ("aabbcc", "abcabc", True),
    ("aaabbc", "abbccc", True),
    ("aaabbc", "aabbcc", False),
    ("aabb", "aacc", False),
    ("abb", "baa", True),
    ("abcd", "dcba", True),
    ("aaaa", "bbbb", False),
    ("a" * 10000 + "b", "b" * 10000 + "a", True),
]

passed = 0

for i, (word1, word2, expected) in enumerate(tests, 1):
    result = closeStrings(word1, word2)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Word 1:   {word1[:30]}")
    print(f"  Word 2:   {word2[:30]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")