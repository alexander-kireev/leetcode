def checkSubarraySum(nums: list[int], k: int) -> bool:
    seen = {nums[0] % k}
    seen.add(0)
    prefix = nums[0]

    for i in range(1, len(nums)):
        num = nums[i]
        prev = nums[i - 1]

        if num % k == 0:
            if prev % k == 0:
                return True
            continue

        prefix += num
        rem = prefix % k

        if rem in seen:
            return True
        seen.add(rem)

    return False


tests = [
    ([1, 2, 12], 6, False),
    ([23, 2, 4, 6, 7], 7, True),
    ([23, 2, 4, 6, 7], 6, True),
    ([23, 2, 6, 4, 7], 6, True),
    ([23, 2, 6, 4, 7], 13, False),
    ([0, 0], 7, True),
    ([0], 7, False),
    ([5, 0, 0], 3, True),
    ([1, 2, 3], 7, False),
    ([1, 2, 3], 5, True),
    ([6], 6, False),
    ([1, 6], 6, False),
    ([6, 6], 6, True),
    ([1, 0, 1, 0, 1], 4, False),
]

for i, (nums, k, expected) in enumerate(tests, 1):
    result = checkSubarraySum(nums, k)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )