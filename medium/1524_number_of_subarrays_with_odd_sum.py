def numOfSubarrays(arr: list[int]) -> int:
    ans = 0
    prefix = 0
    odd = 0
    even = 1

    for num in arr:
        prefix += num

        if prefix % 2 != 0:
            ans += even
            odd += 1
        else:
            ans += odd
            even += 1

    return ans % (10**9 + 7)


tests = [
    ([1, 3, 5], 4),
    ([2, 4, 6], 0),
    ([1, 2, 3, 4, 5, 6, 7], 16),
    ([1, 2, 3], 4),
    ([2, 1, 2, 1], 6),
    ([1, 1, 1, 1], 6),
    ([2, 2, 1, 2, 2], 9),
    ([1], 1),
    ([2], 0),
    ([1, 2], 2),
    ([1] * 100000, 500049986),
]

for i, (arr, expected) in enumerate(tests, 1):
    result = numOfSubarrays(arr)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )