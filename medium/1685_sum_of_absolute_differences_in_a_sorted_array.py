def getSumAbsoluteDifferences(nums: list[int]) -> list[int]:
    right = sum(nums)
    left = 0
    
    elements_on_left = 0
    elements_on_right = len(nums) - 1

    output = []

    for num in nums:
        right -= num
        from_right = abs(right - (num * elements_on_right))
        from_left = abs(left - (num * elements_on_left))

        output.append(from_left + from_right)

        left += num
        
        elements_on_left += 1
        elements_on_right -= 1

    return output



tests = [
    ([2, 3, 5], [4, 3, 5]),
    ([1, 4, 6, 8, 10], [24, 15, 13, 15, 21]),
    ([1, 3, 5, 8], [13, 9, 9, 15]),
    ([1, 2, 3, 4], [6, 4, 4, 6]),
    ([1, 1, 2, 2], [2, 2, 2, 2]),
    ([1, 1, 1], [0, 0, 0]),
    ([1, 10], [9, 9]),
    ([2, 2, 2, 5], [3, 3, 3, 9]),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = getSumAbsoluteDifferences(nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )