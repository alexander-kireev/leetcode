def combinationSum(candidates, target):

    ans = []

    def comb(cur_sum, cur, i):
        if cur_sum == target:
            ans.append(cur)
            return

        if cur_sum > target:
            return

        for j in range(i, len(candidates)):
            temp_sum = cur_sum + candidates[j]
            temp_cur = cur + [candidates[j]]

            comb(temp_sum, temp_cur, j)

    comb(0, [], 0)
    return ans


tests = [
    ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
    ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    ([2], 1, []),
    ([2], 6, [[2, 2, 2]]),
    ([3, 5], 7, []),
    ([3, 2], 7, [[2, 2, 3]]),
    ([1], 4, [[1, 1, 1, 1]]),
    ([2, 4, 6], 6, [[2, 2, 2], [2, 4], [6]]),
    ([2, 3, 4], 4, [[2, 2], [4]]),
    ([7, 8, 9], 3, []),
]


def normalize(result):
    return sorted(tuple(sorted(c)) for c in result)


passed = 0

for i, (candidates, target, expected) in enumerate(tests, 1):
    result = combinationSum(candidates.copy(), target)
    success = normalize(result) == normalize(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")