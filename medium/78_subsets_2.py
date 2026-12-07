def subsets(nums):
    ans = []

    def backtrack(i, subset):
        if i == len(nums):
            ans.append(subset)
            return

        # leave
        backtrack(i + 1, subset)

        # take
        backtrack(i + 1, subset + [nums[i]])
        
    backtrack(0, [])
    
    return ans


tests = [
    ([1, 2, 3], [
        [], [1], [2], [3],
        [1, 2], [1, 3], [2, 3],
        [1, 2, 3]
    ]),
    ([0], [[], [0]]),
    ([1, 2], [[], [1], [2], [1, 2]]),
    ([-1, 0, 1], [
        [], [-1], [0], [1],
        [-1, 0], [-1, 1], [0, 1],
        [-1, 0, 1]
    ]),
    ([5, 3], [[], [5], [3], [5, 3]]),
]

def normalize(result):
    return sorted(tuple(sorted(s)) for s in result)


passed = 0

for i, (nums, expected) in enumerate(tests, 1):
    result = subsets(nums.copy())
    success = normalize(result) == normalize(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {nums}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")