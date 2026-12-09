def numOfPairs(nums, target):
    starts = dict()
    ends = dict()

    for num in nums:

        if target.startswith(num):

            needed = target[len(num):]

            if num not in starts:
                starts[num] = {
                    "str_needed": needed,
                    "count": 0
                }

            starts[num]["count"] += 1

        if target.endswith(num):
            ends[num] = ends.get(num, 0) + 1


    pairs = 0

    for num in starts:

        end = starts[num]["str_needed"]

        if end in ends:
            a = starts[num]["count"]
            b = ends[end]

            if num == end:
                pairs += a * (b - 1)
            
            else:
                pairs += a * b

    return pairs


tests = [
    # (["777", "7", "77", "77"], "7777", 4),
    (["123", "4", "12", "34"], "1234", 2),
    (["1", "1", "1"], "11", 6),
    (["12", "34"], "1234", 1),
    (["12", "34"], "3412", 1),
    (["12", "12"], "1212", 2),
    (["12", "3"], "1212", 0),
    (["1", "2", "3"], "99", 0),
    (["1", "1", "2", "2"], "12", 4),
    (["1234", "12", "34"], "1234", 1),
    (["1", "11", "111"], "1111", 2),
    (["5"] * 100, "55", 9900),
]

passed = 0

for i, (nums, target, expected) in enumerate(tests, 1):
    result = numOfPairs(nums, target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")