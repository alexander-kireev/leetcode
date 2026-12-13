def minRemoveToMakeValid(s):
    stack = []
    output = []

    for i in range(len(s)):
        if s[i] == ")":
            if stack and stack[-1][0] == "(":
                stack.pop()
                continue
            else:
                stack.append([")", i])
        elif s[i] == "(":
            stack.append(["(", i])

    removed = set()

    for r in stack:
        removed.add(r[1])

    for i in range(len(s)):
        if i in removed:
            continue
        output.append(s[i])
    
    return "".join(output)


tests = [
    ("lee(t(c)o)de)", "lee(t(c)o)de"),
    ("a)b(c)d", "ab(c)d"),
    ("))((", ""),
    ("(a(b(c)d)", "a(b(c)d)"),
    ("abc", "abc"),
    ("((abc))", "((abc))"),
    ("(()", "()"),
    ("())", "()"),
    (")a(b)c(", "a(b)c"),
    ("((a", "a"),
    ("a))", "a"),
]


def is_valid(s):
    balance = 0

    for c in s:
        if c == "(":
            balance += 1
        elif c == ")":
            balance -= 1

        if balance < 0:
            return False

    return balance == 0


def is_subsequence(result, original):
    i = 0

    for c in original:
        if i < len(result) and result[i] == c:
            i += 1

    return i == len(result)


passed = 0

for i, (s, expected) in enumerate(tests, 1):
    result = minRemoveToMakeValid(s)

    success = (
        result is not None
        and is_valid(result)
        and len(result) == len(expected)
        and is_subsequence(result, s)
        and result.replace("(", "").replace(")", "")
        == s.replace("(", "").replace(")", "")
    )

    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:            {s}")
    print(f"  Example expected: {expected}")
    print(f"  Actual:           {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")