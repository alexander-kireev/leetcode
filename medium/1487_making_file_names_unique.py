def getFolderNames(names):
    filenames = dict()
    output = []

    for name in names:

        if name not in filenames:
            filenames[name] = 1
            output.append(name)
        else:
            lowest = filenames[name]

            temp = f"{name}({lowest})"

            while temp in filenames:
                lowest += 1
                temp = f"{name}({lowest})"

            filenames[name] = lowest + 1
            filenames[temp] = 1

            output.append(temp)

    return output


tests = [
    (["a", "b", "c"], ["a", "b", "c"]),
    (["gta", "gta(1)", "gta", "avalon"],
     ["gta", "gta(1)", "gta(2)", "avalon"]),
    (["a", "a", "a", "a(1)"],
     ["a", "a(1)", "a(2)", "a(1)(1)"]),
    (["a", "a(2)", "a", "a", "a"],
     ["a", "a(2)", "a(1)", "a(3)", "a(4)"]),
    (["x", "x", "x", "x", "x"],
     ["x", "x(1)", "x(2)", "x(3)", "x(4)"]),
    (["a(1)", "a(1)", "a", "a"],
     ["a(1)", "a(1)(1)", "a", "a(2)"]),
    (["one"], ["one"]),
    (["a"] * 10000,
     ["a"] + [f"a({i})" for i in range(1, 10000)])
]

passed = 0

for i, (names, expected) in enumerate(tests, 1):
    result = getFolderNames(names.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {str(expected)[:150]}")
    print(f"  Actual:   {str(result)[:150]}")
    print()

print(f"Passed: {passed}/{len(tests)}")