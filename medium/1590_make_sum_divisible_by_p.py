def minSubarray(nums: list[int], p: int) -> int:
    best = len(nums)
    total = sum(nums)
    target = total % p
    seen = {0: -1}

    if target == 0:
        return 0

    prefix = 0

    for i, num in enumerate(nums):
        prefix += num
        remainder = (prefix - target) % p

        if remainder in seen:
            best = min(best, (i - seen[remainder]))
        
        seen[prefix % p] = i

    if best == len(nums):
        return -1

    return best

tests = [
    ([3, 1, 4, 2], 6, 1),
    ([6, 3, 5, 2], 9, 2),
    ([1, 2, 3], 3, 0),
    ([1, 2, 3], 7, -1),
    ([100, 100, 100], 3, 0),
    ([1, 2, 3], 5, 1),
    ([2, 3], 4, -1),
    ([2, 2, 2], 4, 1),
    ([4, 4, 2], 6, 1),
    ([8, 1, 2], 5, 1),
    ([5], 7, -1),
    ([5], 5, 0),
]

for i, (nums, p, expected) in enumerate(tests, 1):
    result = minSubarray(nums, p)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )