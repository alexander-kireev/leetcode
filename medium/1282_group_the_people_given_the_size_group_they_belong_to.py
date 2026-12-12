def groupThePeople(groupSizes):
    output = []

    groups = dict()

    for person, size in enumerate(groupSizes):
        if size not in groups:
            groups[size] = []

        groups[size].append(person)

        if len(groups[size]) == size:
            output.append(groups[size])
            groups.pop(size)

    return output


tests = [
    [3, 3, 3, 3, 3, 1, 3],
    [2, 1, 3, 3, 3, 2],
    [1],
    [1, 1, 1, 1],
    [4, 4, 4, 4],
    [2, 2, 2, 2, 2, 2],
    [2, 3, 1, 3, 2, 3],
    [1, 2, 1, 2, 3, 3, 3],
]

passed = 0

for i, sizes in enumerate(tests, 1):
    result = groupThePeople(sizes[:])

    valid = (
        result is not None
        and sorted(p for group in result for p in group)
        == list(range(len(sizes)))
        and all(
            len(group) == sizes[p]
            for group in result
            for p in group
        )
    )

    passed += valid

    print(f"Test {i}: {'PASS' if valid else 'FAIL'}")
    print(f"  Input:  {sizes}")
    print(f"  Actual: {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")