def permute(nums):
    ans = []

    def perms(cur, available):
        if not available:
            ans.append(cur)
            return

        for num in available:
            perms(cur + [num], available.difference({num}))

    perms([], set(nums))
    return ans




tests = [
    ([1, 2, 3], [
        [1, 2, 3], [1, 3, 2],
        [2, 1, 3], [2, 3, 1],
        [3, 1, 2], [3, 2, 1]
    ]),
    ([0, 1], [[0, 1], [1, 0]]),
    ([1], [[1]]),
    ([-1, 0, 1], [
        [-1, 0, 1], [-1, 1, 0],
        [0, -1, 1], [0, 1, -1],
        [1, -1, 0], [1, 0, -1]
    ]),
    ([5, 3], [[5, 3], [3, 5]]),
]

def normalize(result):
    return sorted(tuple(p) for p in result)


passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = permute(nums.copy())
    success = normalize(result) == normalize(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")