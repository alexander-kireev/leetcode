def subarraySum(nums: list[int], k: int) -> int:
    counts = {0: 1}
    prefix = 0
    ans = 0

    for i in range(len(nums)):
        prefix += nums[i]
        needed = prefix - k

        ans += counts.get(needed, 0)
        counts[prefix] = counts.get(prefix, 0) + 1

    return ans
    # subarrays = {
        # 1: 1
        # 0: 1
        #
    #}
    # [1, -1, 1, 1]   k=1   ans=5
    # 
    pass


tests = [
    ([1, 1, 1], 2, 2),
    ([1, 2, 3], 3, 2),
    ([1, -1, 1, 1], 1, 5),
    ([0, 0, 0], 0, 6),
    ([1, -1, 1, -1], 0, 4),
    ([-1, -1, 1], 0, 1),
    ([3, -2, 2, 3], 3, 4),
    ([5], 5, 1),
    ([5], 0, 0),
    ([1, 2, 3], 10, 0),
]

for i, (nums, k, expected) in enumerate(tests, 1):
    result = subarraySum(nums, k)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )