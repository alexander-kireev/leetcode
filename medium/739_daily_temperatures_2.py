
def dailyTemperatures(temperatures):
    answer = [0] * len(temperatures)
    stack = []

    for cur, temp in enumerate(temperatures):

        while stack and temp > stack[-1][0]:
            _, i = stack.pop()
            answer[i] = cur - i

        stack.append([temp, cur])

    return answer


tests = [
    ([73, 74, 75, 71, 69, 72, 76, 73],
     [1, 1, 4, 2, 1, 1, 0, 0]),

    ([30, 40, 50, 60], [1, 1, 1, 0]),
    ([30, 60, 90], [1, 1, 0]),
    ([90, 80, 70, 60], [0, 0, 0, 0]),
    ([50, 50, 50], [0, 0, 0]),
    ([50, 50, 60], [2, 1, 0]),
    ([70], [0]),
    ([80, 70, 60, 90], [3, 2, 1, 0]),
    ([70, 80, 70, 80, 90], [1, 3, 1, 1, 0]),
]

passed = 0

for i, (temperatures, expected) in enumerate(tests, 1):
    result = dailyTemperatures(temperatures.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")