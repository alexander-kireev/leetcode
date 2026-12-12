def buildArray(target, n):
    stack = []
    output = []

    i = 0
    nxt = 1

    while len(stack) != len(target):
        stack.append(nxt)
        output.append("Push")

        if stack[i] != target[i]:
            output.append("Pop")
            stack.pop()
        else:
            i += 1

        nxt += 1

    return output

tests = [
    ([1, 3], 3, ["Push", "Push", "Pop", "Push"]),
    ([1, 2, 3], 3, ["Push", "Push", "Push"]),
    ([1, 2], 4, ["Push", "Push"]),
    ([2], 4, ["Push", "Pop", "Push"]),
    ([4], 4, ["Push", "Pop"] * 3 + ["Push"]),
    ([1], 10, ["Push"]),
    ([2, 4], 5, ["Push", "Pop", "Push", "Push", "Pop", "Push"]),
    ([1, 4, 5], 7, ["Push", "Push", "Pop", "Push", "Pop", "Push", "Push"]),
]

passed = 0

for i, (target, n, expected) in enumerate(tests, 1):
    result = buildArray(target, n)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {target}, n={n}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")