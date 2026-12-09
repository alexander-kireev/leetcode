from collections import deque

def leastInterval(tasks, n):

    chars = dict()

    for t in tasks:
        chars[t] = chars.get(t, 0) + 1

    counts = []

    for c in chars:
        counts.append([chars[c], c])

    assigned_tasks = 0
    intervals = 0

    while assigned_tasks < len(tasks):

            counts.sort(reverse=True)
            while counts and counts[-1][0] == 0:
                counts.pop()

            for i in range(n + 1):
                intervals += 1

                if i >= len(counts):
                    continue

                assigned_tasks += 1

                counts[i][0] -= 1

                if assigned_tasks == len(tasks):
                     break

    return intervals


tests = [
    (list("AAABBB"), 2, 8),
    (list("AAABBB"), 0, 6),
    (list("AAABBB"), 1, 6),
    (list("AAAA"), 3, 13),
    (list("ABCD"), 3, 4),
    (list("AAAABB"), 2, 10),
    (list("AAABBBCCC"), 2, 9),
    (list("AAABBCC"), 2, 7),
    (list("AAAABBBBCCCC"), 3, 15),
    (list("AAABBC"), 3, 9),
    (["A"], 100, 1),
    (list("AABB"), 10, 13),
    (["A"] * 1000, 2, 2998),
]

passed = 0

for i, (tasks, n, expected) in enumerate(tests, 1):
    result = leastInterval(tasks.copy(), n)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")