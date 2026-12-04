def groupAnagrams(strs):
    my_map = dict()

    for s in strs:
        chars = list(s)
        chars.sort()
        result = "".join(chars)

        if result not in my_map:
            my_map[result] = []

        my_map[result].append(s)
        
    output = []
    for s in my_map:
        output.append(my_map[s])

    return output


tests = [
    (
        ["eat", "tea", "tan", "ate", "nat", "bat"],
        [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    ),
    ([""], [[""]]),
    (["a"], [["a"]]),
    (["a", "b", "c"], [["a"], ["b"], ["c"]]),
    (["ab", "ba", "ab"], [["ab", "ba", "ab"]]),
    (["", "", "a"], [["", ""], ["a"]]),
    (["abc", "bca", "cab", "xyz", "zyx"],
     [["abc", "bca", "cab"], ["xyz", "zyx"]]),
    (["aab", "aba", "baa", "abb", "bab"],
     [["aab", "aba", "baa"], ["abb", "bab"]]),
    (["a", "aa", "aaa"], [["a"], ["aa"], ["aaa"]]),
    (["listen", "silent", "enlist", "google", "gogole"],
     [["listen", "silent", "enlist"], ["google", "gogole"]]),
]


def normalise(groups):
    return sorted(tuple(sorted(group)) for group in groups)


passed = 0

for i, (strs, expected) in enumerate(tests, 1):
    result = groupAnagrams(strs.copy())
    success = result is not None and (
        normalise(result) == normalise(expected)
    )
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {strs}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")