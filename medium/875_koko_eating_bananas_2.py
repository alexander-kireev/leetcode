import math

def minmidingSpeed(piles, h):
    
    l = 1
    r = max(piles)

    while l <= r:
        mid = (l + r) // 2

        hours_available = h

        for i in range(len(piles) - 1, -1, -1):
            hours_needed = math.ceil(piles[i] / mid)
            hours_available -= hours_needed

            if hours_available < 0:
                break

        if hours_available >= 0:
            r = mid - 1
        else:
            l = mid + 1

    return l




tests = [
    ([3, 6, 7, 11], 8, 4),
    ([30, 11, 23, 4, 20], 5, 30),
    ([30, 11, 23, 4, 20], 6, 23),
    ([1], 1, 1),
    ([10], 2, 5),
    ([10], 3, 4),
    ([10], 20, 1),
    ([1, 1, 1, 1], 4, 1),
    ([4, 4, 4, 4], 8, 2),
    ([4, 4, 4, 4], 7, 4),
    ([2, 5, 9], 3, 9),
    ([2, 5, 9], 16, 1),
    ([1000000000], 2, 500000000),
    ([1000000000, 1000000000], 3, 1000000000),
    ([312884470], 968709470, 1),
]

passed = 0

for i, (piles, h, expected) in enumerate(tests, 1):
    result = minmidingSpeed(piles.copy(), h)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Piles:    {piles}")
    print(f"  Hours:    {h}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")