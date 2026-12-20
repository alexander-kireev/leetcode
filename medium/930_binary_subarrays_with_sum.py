def numSubarraysWithSum(nums: list[int], goal: int) -> int:
    seen = {0: 1}
    prefix = 0
    ans = 0

    for num in nums:
        prefix += num
        need = prefix - goal
        ans += seen.get(need, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
        
    return ans
    


tests = [
    ([1, 0, 1, 0, 1], 2, 4),
    ([0, 0, 0, 0, 0], 0, 15),
    ([1, 1, 1, 1], 2, 3),
    ([0, 0, 1, 0, 0], 1, 9),
    ([1], 1, 1),
    ([1], 0, 0),
    ([0], 0, 1),
    ([1, 0, 0, 1], 0, 3),
    ([1, 0, 1], 3, 0),
    ([0, 1, 0, 1, 0], 2, 4),
]

for i, (nums, goal, expected) in enumerate(tests, 1):
    result = numSubarraysWithSum(nums, goal)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )