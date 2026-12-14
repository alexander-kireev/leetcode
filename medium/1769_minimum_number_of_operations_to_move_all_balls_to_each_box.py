def minOperations(boxes):
    n = len(boxes)
    pre = []
    post = []

    for _ in range(n):
        pre.append([0,0])
        post.append([0,0])

    for i in range(1, n):
        pre[i][0] = pre[i - 1][0]
        pre[i][1] = pre[i - 1][0] + pre[i - 1][1]

        if boxes[i - 1] == "1":
            pre[i][0] += 1
            pre[i][1] += 1

    for i in range(n - 2, -1, -1):
        post[i][0] = post[i + 1][0]
        post[i][1] = post[i + 1][0] + post[i + 1][1]

        if boxes[i + 1] == "1":
            post[i][0] += 1
            post[i][1] += 1

    output = []
    for i in range(n):
        output.append(pre[i][1] + post[i][1])

    return output

tests = [
    ("110", [1,1,3]),
    ("001011", [11,8,5,4,3,4]),
    ("0", [0]),
    ("1", [0]),
    ("0000", [0,0,0,0]),
    ("1000", [0,1,2,3]),
    ("0001", [3,2,1,0]),
    ("1001", [3,3,3,3]),
    ("1111", [6,4,4,6]),
    ("10101", [6,5,4,5,6]),
    ("01010", [4,2,2,2,4]),
    ("111", [3,2,3]),
]

passed = 0

for i, (boxes, expected) in enumerate(tests, 1):
    result = minOperations(boxes)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")