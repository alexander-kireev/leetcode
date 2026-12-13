def maxVowels(s, k):
    VOWELS = {"a", "e", "i", "o", "u"}
    cur_vowels = 0
    max_vowels = 0

    for i, c in enumerate(s):
        if c in VOWELS:
            cur_vowels += 1

        if i >= k and s[i - k] in VOWELS:
            cur_vowels -= 1

        max_vowels = max(max_vowels, cur_vowels)

    return max_vowels


tests = [
    ("abciiidef", 3, 3),
    ("aeiou", 2, 2),
    ("leetcode", 3, 2),
    ("rhythms", 4, 0),
    ("a", 1, 1),
    ("b", 1, 0),
    ("abababab", 3, 2),
    ("aaaaa", 5, 5),
    ("abcde", 5, 2),
    ("bcdfaeiou", 5, 5),
    ("aeioubcdfg", 5, 5),
    ("weallloveyou", 7, 4),
]

passed = 0

for i, (s, k, expected) in enumerate(tests, 1):
    result = maxVowels(s, k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")