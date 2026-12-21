def sortJumbled(mapping: list[int], nums: list[int]) -> list[int]:
    mapped = []

    for num in nums:
        str_num = str(num)
        temp = []

        for c in str_num:
            temp.append(str(mapping[ord(c) - 48]))

        temp = "".join(temp)
        temp = int(temp)

        mapped.append([num, temp])

    mapped.sort(key=lambda x: x[1])

    output = []

    for pair in mapped:
        output.append(pair[0])

    return output



tests = [
    (
        [8, 9, 4, 0, 2, 1, 3, 5, 7, 6],
        [991, 338, 38],
        [338, 38, 991]
    ),
    (
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        [789, 456, 123],
        [123, 456, 789]
    ),
    (
        [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
        [0, 1, 2, 9],
        [9, 2, 1, 0]
    ),
    (
        [1, 0, 2, 3, 4, 5, 6, 7, 8, 9],
        [12, 2, 10, 0, 1],
        [1, 10, 0, 12, 2]
    ),
]

for i, (mapping, nums, expected) in enumerate(tests, 1):
    result = sortJumbled(mapping, nums)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )