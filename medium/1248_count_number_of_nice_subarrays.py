def numberOfSubarrays(nums: list[int], k: int) -> int:
    seen = {0: 1}
    prefix = 0
    ans = 0

    for num in nums:
        if num % 2 == 1:
            prefix += 1

        need = prefix - k
        ans += seen.get(need, 0)
        seen[prefix] = seen.get(prefix, 0) + 1

    return ans


tests = [
    ([1, 1, 2, 1, 1], 3, 2),
    ([2, 4, 6], 1, 0),
    ([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2, 16),
    ([1, 3, 5, 7], 2, 3),
    ([2, 1, 2, 2], 1, 6),
    ([1], 1, 1),
    ([2], 1, 0),
    ([1, 2, 3, 4, 5], 3, 1),
    ([1, 2, 3], 1, 4),
    ([2, 2, 1, 2, 2], 1, 9),
]

for i, (nums, k, expected) in enumerate(tests, 1):
    result = numberOfSubarrays(nums, k)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )