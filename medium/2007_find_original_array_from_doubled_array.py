

def findOriginalArray(changed):
    n = len(changed)

    if n % 2 != 0:
        return []

    counts = dict()
    for num in changed:
        counts[num] = counts.get(num, 0) + 1

    changed.sort()

    og = [] 

    for i in range(n):
        num = changed[i]

        if num not in counts:
            continue

        doubled = num * 2

        if doubled not in counts:
            return []

        og.append(num)

        counts[doubled] -= 1
        if counts[doubled] == 0:
            counts.pop(doubled)

        if num not in counts:
            return []
        
        counts[num] -= 1
        if counts[num] == 0:
            counts.pop(num)

        if not counts:
            return og
    
    return []

tests = [
    ([1, 3, 4, 2, 6, 8], [1, 3, 4]),
    ([6, 3, 0, 1], []),
    ([1], []),
    ([0, 0, 0, 0], [0, 0]),
    ([0, 0, 0, 2], []),
    ([1, 2, 2, 4], [1, 2]),
    ([1, 1, 2, 2], [1, 1]),
    ([8, 4, 2, 1], [1, 4]),
    ([0, 0, 1, 2], [0, 1]),
    ([2, 2, 2, 4], []),
    ([4, 8, 4, 8, 2, 1], [1, 4, 4]),
]

passed = 0

for i, (changed, expected) in enumerate(tests, 1):
    result = findOriginalArray(changed.copy())
    success = sorted(result) == sorted(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {changed}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")