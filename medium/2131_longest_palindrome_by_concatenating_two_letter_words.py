def longestPalindrome(words):
    counts = dict()

    for w in words:
        counts[w] = counts.get(w, 0) + 1

    seen = set()
    chars = 0
    center = False

    for key in counts:
        complement = key[::-1]

        if key in seen or complement in seen:
            continue

        if complement not in counts:
            continue

        if key == complement:
            
            pairs = counts[key] // 2
            counts[key] -= pairs * 2
            chars += pairs * 4

            if not center and counts[key] > 0:
                center = True
                chars += 2

        else:
            chars += min(counts[key], counts[complement]) * 4

        seen.add(key)
        seen.add(complement)

    return chars



tests = [
    (["bb", "bb"], 4),
    (["lc","cl","gg"], 6),
    (["ab","ty","yt","lc","cl","ab"], 8),
    (["cc","ll","xx"], 2),
    (["ab"], 0),
    (["aa"], 2),
    (["ab","ba"], 4),
    (["ab","ab","ba"], 4),
    (["aa","aa","aa"], 6),
    (["aa","bb","cc"], 2),
    (["aa","aa","bb","bb","cc"], 10),
    (["ab","ba","ab","ba","cc","dd"], 10),
    (["ab","cd","ef"], 0),
    (["aa","aa","aa","bb","bb","bb"], 10),
]

passed = 0

for i, (words, expected) in enumerate(tests, 1):
    result = longestPalindrome(words)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")