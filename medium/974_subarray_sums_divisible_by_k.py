def subarraysDivByK(nums: list[int], k: int) -> int:
    seen = {0: 1}
    ans = 0
    prefix = 0

    for num in nums:
        prefix += num
        remainder = prefix % k

        ans += seen.get(remainder, 0)
        seen[remainder] = seen.get(remainder, 0) + 1

    return ans


tests = [
    ([4, 5, 0, -2, -3, 1], 5, 7),
    ([5], 9, 0),
    ([-1, 2, 9], 2, 2),
    ([0, 0, 0], 3, 6),
    ([2, -2, 2, -2], 2, 10),
    ([1, 2, 3, 4, 5], 3, 7),
    ([-3, 1, 2], 3, 3),
    ([1, 1, 1], 2, 2),
    ([-5], 5, 1),
    ([1, 1, 1], 5, 0),
]

for i, (nums, k, expected) in enumerate(tests, 1):
    result = subarraysDivByK(nums, k)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )