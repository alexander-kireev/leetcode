from collections import Counter


def frequencySort(s):
    # build map char: freq
    char_to_count = dict()

    for c in s:
        char_to_count[c] = char_to_count.get(c, 0) + 1

    counts = []

    for c in char_to_count:
        counts.append((char_to_count[c], c))

    counts.sort(reverse=True)

    output = []

    for count, char in counts:
        output += [char] * count

    return "".join(output)

def validate(s, result):
    if not isinstance(result, str):
        return False

    if Counter(s) != Counter(result):
        return False

    counts = Counter(s)
    seen = set()
    prev = None

    for c in result:
        if prev is not None and counts[c] > counts[prev]:
            return False

        if c != prev:
            if c in seen:
                return False

            seen.add(c)

        prev = c

    return True


tests = [
    "tree",
    "cccaaa",
    "Aabb",
    "a",
    "abcdef",
    "aaaaaa",
    "aabbcccdddd",
    "112233333",
    "AaAaBBBc",
    "z" * 10000 + "b" * 5000 + "a" * 1000,
]

passed = 0

for i, s in enumerate(tests, 1):
    result = frequencySort(s)
    success = validate(s, result)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:  {s[:60]}")
    print(f"  Actual: {str(result)[:60]}")
    print()

print(f"Passed: {passed}/{len(tests)}")