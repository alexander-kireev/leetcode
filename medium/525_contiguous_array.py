def findMaxLength(nums: list[int]) -> int:
    difference = {0: [0,0]}
    prefix = [0, 0]
    best = 0

    for num in nums:
        if num == 0:
            prefix[0] += 1
        else:
            prefix[1] += 1

        needed = prefix[0] - prefix[1]
        

        if needed in difference:
            best = max(best, (prefix[0] - difference[needed][0]) * 2)

        if needed not in difference:
            difference[needed] = prefix.copy()

    return best


tests = [
    ([0, 1], 2),
    ([0, 1, 0], 2),
    ([0, 0, 1, 1], 4),
    ([0, 0, 0], 0),
    ([1, 1, 1], 0),
    ([0, 1, 1, 0, 1, 1, 1, 0], 4),
    ([1, 1, 0, 1, 0, 0, 1], 6),
    ([0], 0),
    ([0, 1, 0, 1, 0, 1], 6),
    ([1, 1, 1, 0, 0], 4),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = findMaxLength(nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )