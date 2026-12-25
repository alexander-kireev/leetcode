def numRescueBoats(people: list[int], limit: int) -> int:
    boats = 0
    n = len(people)
    l, r = 0, n - 1
    people.sort()

    while l <= r:
        boats += 1

        if l < r and people[l] + people[r] <= limit:
            l += 1

        r -= 1

    return boats



tests = [
    ([1, 2], 3, 1),
    ([3, 2, 2, 1], 3, 3),
    ([3, 5, 3, 4], 5, 4),
    ([1, 1, 1, 1, 2, 2], 3, 3),
    ([2, 2, 2], 3, 3),
    ([2, 2, 2], 4, 2),
    ([5], 5, 1),
    ([1, 2, 3, 4, 5], 6, 3),
    ([1, 1, 1, 5, 5, 5], 5, 5),
    ([1, 2, 2, 3, 3, 4], 5, 3),
]

for i, (people, limit, expected) in enumerate(tests, 1):
    actual = numRescueBoats(people, limit)
    print(
        f"Test {i}: {'PASS' if actual == expected else 'FAIL'}"
        f" | Expected: {expected} | Actual: {actual}"
    )