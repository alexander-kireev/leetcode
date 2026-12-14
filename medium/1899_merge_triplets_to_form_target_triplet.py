def mergeTriplets(triplets, target):

    n = len(triplets)
    cur_best = [-1,-1,-1]

    for i in range(len(target)):

        for t in triplets:

            if t[i] != target[i]:
                continue
            
            valid = True

            for k in range(len(t)):
                if t[k] > target[k]:
                    valid = False

            if valid:
                
                for l in range(len(t)):
                    cur_best[l] = max(cur_best[l], t[l])

                break
            
    return cur_best == target

    for i in range(n):
        cur = triplets[i]

        if cur[0] != target[0]:
            continue

        if cur[1] > target[1] or cur[2] > target[2]:
            continue

        cur_best = cur
        break

    for i in range(n):
        cur = triplets[i]

        if cur[1] != target[1]:
            continue

        if cur[0] > target[0] or cur[2] > target[2]:
            continue

        for j in range(len(cur_best)):
            cur_best[j] = max(cur_best[j], cur[j])

        break

    for i in range(n):
        cur = triplets[i]

        if cur[2] != target[2]:
            continue

        if cur[0] > target[0] or cur[1] > target[1]:
            continue

        for j in range(len(cur_best)):
            cur_best[j] = max(cur_best[j], cur[j])

    return cur_best == target


tests = [
    ([[2,5,3],[1,8,4],[1,7,5]], [2,7,5], True),
    ([[3,4,5],[4,5,6]], [3,2,5], False),
    ([[2,5,3],[2,3,4],[1,2,5],[5,2,3]], [5,5,5], True),
    ([[1,1,1]], [1,1,1], True),
    ([[1,2,3],[3,2,1]], [3,2,3], True),
    ([[1,2,3],[3,2,1]], [3,3,3], False),
    ([[4,2,2],[2,4,2],[2,2,4]], [3,3,3], False),
    ([[3,1,1],[1,3,1],[1,1,3]], [3,3,3], True),
    ([[3,3,4],[1,1,3]], [3,3,3], False),
]

passed = 0

for i, (triplets, target, expected) in enumerate(tests, 1):
    result = mergeTriplets(triplets, target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Triplets: {triplets}")
    print(f"  Target:   {target}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")