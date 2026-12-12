def compressedString(word):
    comp = ""
    i = 0

    while i < len(word):
        char = word[i]

        j = i + 1

        while j < len(word) and word[j] == char and j - i < 9:
            j += 1
        
        comp += f"{str(j - i)}{char}"
        i = j
        
    return comp


tests = [
    ("abcde", "1a1b1c1d1e"),
    ("aaaaaaaaaaaaaabb", "9a5a2b"),
    ("a", "1a"),
    ("aaaaaaaaa", "9a"),
    ("aaaaaaaaaa", "9a1a"),
    ("aaabbcccc", "3a2b4c"),
    ("ababab", "1a1b1a1b1a1b"),
    ("a" * 18, "9a9a"),
    ("a" * 20 + "b" * 10, "9a9a2a9b1b"),
    ("aabbaaa", "2a2b3a"),
]

passed = 0

for i, (word, expected) in enumerate(tests, 1):
    result = compressedString(word)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {word}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")