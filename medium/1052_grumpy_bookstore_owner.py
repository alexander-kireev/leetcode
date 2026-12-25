def maxSatisfied(customers: list[int], grumpy: list[int], minutes: int) -> int:
    total_customers = 0
    max_window = 0
    cur_window = 0
    dissatisfied_customers = 0

    for r in range(len(customers)):
        total_customers += customers[r]

        if grumpy[r]:
            cur_window += customers[r]
            dissatisfied_customers += customers[r]
            
        if r >= minutes and grumpy[r - minutes]:
            cur_window -= customers[r - minutes]

        max_window = max(max_window, cur_window)

    return total_customers - (dissatisfied_customers - max_window)


tests = [
    ([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3, 16),
    ([1], [0], 1, 1),
    ([5], [1], 1, 5),
    ([2, 4, 6], [0, 0, 0], 2, 12),
    ([2, 4, 6], [1, 1, 1], 2, 10),
    ([4, 10, 10], [1, 1, 0], 2, 24),
    ([8, 1, 1, 8], [1, 1, 1, 1], 2, 9),
    ([3, 5, 2, 7], [1, 0, 1, 0], 4, 17),
]

for i, (customers, grumpy, minutes, expected) in enumerate(tests, 1):
    actual = maxSatisfied(customers, grumpy, minutes)
    print(
        f"Test {i}: {'PASS' if actual == expected else 'FAIL'}"
        f" | Expected: {expected} | Actual: {actual}"
    )