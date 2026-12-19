def minDeletion(nums: list[int]) -> int:
    n = len(nums)
    cur = 0
    deleted = 0

    while cur < n:

        last = nums[cur]

        nxt = cur + 1

        while nxt < n and nums[nxt] == last:
            nxt += 1
            deleted += 1

        cur = nxt + 1

    remaining = n - deleted

    if remaining % 2 != 0:
        return deleted + 1

    return deleted



tests = [
    ([1, 1, 2, 3, 5], 1),
    ([1, 1, 2, 2, 3, 3], 2),
    ([1, 2, 3, 4], 0),
    ([7, 7, 7, 7, 7], 5),
    ([1], 1),
    ([1, 2, 2, 3], 0),
    ([1, 1, 2, 2, 3, 4], 2),
    ([1, 1, 1, 2, 2, 3, 3], 3),
    ([1, 2, 3, 4, 5], 1),
    ([1, 2, 1, 2, 1, 2], 0),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = minDeletion(nums.copy())
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )