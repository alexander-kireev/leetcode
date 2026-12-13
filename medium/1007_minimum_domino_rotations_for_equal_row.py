

def minDominoRotations(tops, bottoms):
    n = len(tops)
    t_map = dict()
    b_map = dict()

    for i, num in enumerate(tops):
        if num not in t_map:
            t_map[num] = set()

        t_map[num].add(i)

    for i, num in enumerate(bottoms):
        if num not in b_map:
            b_map[num] = set()

        b_map[num].add(i)


    min_change = n

    for num in t_map:
        have = len(t_map[num])
        need = n - have

        if need == 0:
            return 0

        if num not in b_map:
            continue

        diff = b_map[num].difference(t_map[num])

        if len(diff) >= need:
            min_change = min(min_change, need)


    for num in b_map:
        have = len(b_map[num])
        need = n - have

        if need == 0:
            return 0

        if num not in t_map:
            continue

        diff = t_map[num].difference(b_map[num])

        if len(diff) >= need:
            min_change = min(min_change, need)

    
    if min_change == n:
        return -1

    return min_change


  



    

tests = [
    ([2,1,2,4,2,2], [5,2,6,2,3,2], 2),
    ([3,5,1,2,3], [3,6,3,3,4], -1),
    ([1,1,1], [2,3,4], 0),
    ([2,3,4], [1,1,1], 0),
    ([1,2,1,2], [2,1,2,1], 2),
    ([1,2,2], [2,1,1], 1),
    ([1,1,2], [1,2,3], -1),
    ([6,6,6], [6,6,6], 0),
    ([1,2], [2,1], 1),
    ([1,1,1,2], [2,2,2,1], 1),
]

passed = 0

for i, (tops, bottoms, expected) in enumerate(tests, 1):
    result = minDominoRotations(tops, bottoms)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")