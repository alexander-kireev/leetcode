def minOperations(nums: list[int], queries: list[int]) -> list[int]:
    right = sum(nums)
    left = 0
    nums.sort()

    for i in range(len(queries)):
        queries[i] = [queries[i], i]

    queries.sort(key=lambda x: x[0])

    elements_on_right = len(nums)
    elements_on_left = 0

    output = []
    ni = 0
    qi = 0

    while qi < len(queries):
        num = queries[qi][0]

        if ni == len(nums):
            from_left = (elements_on_left * num) - left
            output.append([from_left, queries[qi][1]])
            qi += 1

        elif num > nums[ni]:
            left += nums[ni]
            right -= nums[ni]
            elements_on_right -= 1
            elements_on_left += 1
            ni += 1
        else:
            from_right = right - (elements_on_right * num)
            from_left = (elements_on_left * num) - left
            output.append([from_left + from_right, queries[qi][1]])
            qi += 1

    output.sort(key=lambda x: x[1])

    for i in range(len(output)):
        output[i] = output[i][0]

    return output


tests = [
    ([47,50,97,58,87,72,41,63,41,51,17,21,7,100,69,66,79,92,84,9,57,26,26,28,83,38],
     [50,84,76,41,64,82,20,22,64,7,38,92,39,28,22,3,41,46,47,50,88,51,9,49,38,67,26,65,89,27,71,25,77,72,65,41,84,68,51,26,84,24,79,41,96,83,92,9,93,84,35,70,74,79,37,38,26,26,41,26],
     [607,855,747,655,633,825,943,905,633,1227,685,1009,675,805,905,1331,655,625,619,607,929,605,1179,611,685,653,833,639,949,819,689,851,759,699,639,655,855,661,605,833,855,869,783,655,1097,839,1009,1179,1031,855,721,679,723,783,697,685,833,833,655,833]),
    ([3, 1, 6, 8], [1, 5], [14, 10]),
    ([2, 9, 6, 3], [10], [20]),
    ([1, 2, 3], [1, 2, 3, 4], [3, 2, 3, 6]),
    ([5, 5, 5], [1, 5, 10], [12, 0, 15]),
    ([1, 10], [2, 5, 10], [9, 9, 9]),
    ([2, 2, 4, 4], [1, 2, 3, 4, 5], [8, 4, 4, 4, 8]),
    ([7], [2, 7, 12], [5, 0, 5]),
    ([8, 1, 4, 6], [3, 7], [11, 11]),
]

for i, (nums, queries, expected) in enumerate(tests, 1):
    result = minOperations(nums.copy(), queries)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )