def numDecodings(s):
    
    prev = 1
    prev_prev = 1

    if int(s[0]) == 0:
        return 0

    for i in range(1, len(s)):
        cur_num = int(s[i])
        prev_num = int(s[i - 1])
        comb = int(s[i - 1] + s[i])

        temp = 0

        if 0 < cur_num:
            temp += 1

        if 10 < comb <= 26:
            temp += 1

        if comb == 20:
            temp -= 1

        temp_prev = max()

        if cur_num == 0 and prev_num == 0:
            return 0

        if comb == 10 or comb == 20:
            temp_prev = prev_prev
            temp_prev_prev = prev - prev_prev
            prev = temp_prev
            prev_prev = temp_prev_prev
            continue

        if cur_num == 0:
            return 0

        if 10 <= comb <= 26:
            temp = prev + prev_prev
            prev_prev = prev
            prev = temp
            continue

    return prev
    


tests = [
    ("123123", 9),
    ("12", 2),
    ("226", 3),
    ("06", 0),
    ("0", 0),
    ("1", 1),
    ("10", 1),
    ("20", 1),
    ("30", 0),
    ("27", 1),
    ("26", 2),
    ("111", 3),
    ("1111", 5),
    ("101", 1),
    ("100", 0),
    ("2101", 1),
    ("2260", 0),
    ("1212", 5),
    ("11106", 2),
    ("1" * 30, 1346269),
]

passed = 0

for i, (s, expected) in enumerate(tests, 1):
    result = numDecodings(s)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {s}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")