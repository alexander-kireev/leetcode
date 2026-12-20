def distance(nums: list[int]) -> list[int]:
    positions = dict()

    for i, num in enumerate(nums):
        if num not in positions:
            positions[num] = []

        positions[num].append(i)


    output = [0] * len(nums)

    for p in positions:
        arr = positions[p]

        right = sum(arr)
        left = 0

        elements_on_left = 0
        elements_on_right = len(arr) - 1

        for i in arr:
            right -= i

            from_right = right - (i * elements_on_right)
            from_left = (i * elements_on_left) - left

            distance = from_right + from_left

            output[i] = distance

            left += i

            elements_on_left += 1
            elements_on_right -= 1

    return output


tests = [
    ([1, 3, 1, 1, 2], [5, 0, 3, 4, 0]),
    ([0, 5, 3], [0, 0, 0]),
    ([1, 1, 1, 1], [6, 4, 4, 6]),
    ([1, 2, 1, 2, 1], [6, 2, 4, 2, 6]),
    ([7], [0]),
    ([4, 4, 5, 4], [4, 3, 0, 5]),
    ([1, 2, 3, 4], [0, 0, 0, 0]),
    ([5, 1, 1, 5], [3, 1, 1, 3]),
]

for i, (nums, expected) in enumerate(tests, 1):
    result = distance(nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )