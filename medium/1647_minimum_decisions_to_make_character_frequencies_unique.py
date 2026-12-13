def minDeletions(s):
    to_delete = 0
    counts = dict()

    for c in s:
        counts[c] = counts.get(c, 0) + 1

    num_to_char = dict()

    for c in counts:
        count = counts[c]

        if count not in num_to_char:
            num_to_char[count] = []

        num_to_char[count].append(c)

    taken = set(num_to_char.keys())

    for num in num_to_char:
        chars = num_to_char[num]

        if len(chars) > 1:

            for i in range(1, len(chars)):
                c = chars[i]
                new_count = num

                while new_count in taken:
                    to_delete += 1
                    new_count -= 1

                if new_count == 0:
                    continue

                taken.add(new_count)

    return to_delete


tests = [
    ("aab", 0),
    ("aaabbbcc", 2),
    ("ceabaacb", 2),
    ("a", 0),
    ("aaaaaa", 0),
    ("abcdef", 5),
    ("aabbcc", 3),
    ("aaabbbccc", 3),
    ("aaaabbcc", 1),
    ("aaaabbbbccccdddd", 6),
    ("aaaaabbbbcccdde", 0),
    ("aabb", 1),
    ("abcabcabc", 3),
]

passed = 0

for i, (s, expected) in enumerate(tests, 1):
    result = minDeletions(s)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {s}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")