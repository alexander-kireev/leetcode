import heapq

def findKthLargest(nums, k):
    heap = []

    for num in nums:
        heapq.heappush(heap, num)

        if len(heap) > k:
            heapq.heappop(heap)

    return heap[0]


tests = [
    ([3, 2, 1, 5, 6, 4], 2, 5),
    ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
    ([1], 1, 1),
    ([5, 5, 5], 2, 5),
    ([-1, -2, -3], 2, -2),
    ([1, 2, 3, 4, 5], 1, 5),
    ([1, 2, 3, 4, 5], 5, 1),
    ([7, 6, 5, 4, 3, 2, 1], 3, 5),
    ([0, -1, 5, 5, 2], 3, 2),
    (list(range(100000)), 10, 99990),
]

passed = 0

for i, (nums, k, expected) in enumerate(tests, 1):
    result = findKthLargest(nums.copy(), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")