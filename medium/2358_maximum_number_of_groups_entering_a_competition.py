def maximumGroups(grades: list[int]) -> int:
    remaining = len(grades)

    needed = 1
    groups = 0

    while remaining >= needed:
        remaining -= needed
        groups += 1
        needed += 1

    return groups



tests = [
    ([10, 6, 12, 7, 3, 5], 3),
    ([8, 8], 1),
    ([1], 1),
    ([1, 1, 1], 2),
    ([5] * 5, 2),
    ([5] * 6, 3),
    ([5] * 9, 3),
    ([5] * 10, 4),
    ([5] * 14, 4),
    ([5] * 15, 5),
]

for i, (grades, expected) in enumerate(tests, 1):
    result = maximumGroups(grades.copy())
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )