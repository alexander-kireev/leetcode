def minimumRounds(tasks: list[int]) -> int:
    tasks_map = dict()
    rounds = 0

    for t in tasks:
        tasks_map[t] = tasks_map.get(t, 0) + 1


    for count in tasks_map.values():
        if count == 1:
            return -1
        
        if count % 3 == 0:
            rounds += count // 3
        elif count % 3 == 1:
            rounds += (count // 3) + 1
        elif count % 3 == 2:
            rounds += (count // 3) + 1

    return rounds


tests = [
    ([69,65,62,64,70,68,69,67,60,65,69,62,65,65,61,66,68,61,65,63,60,66,68,66,67,65,63,65,70,69,70,62,68,70,60,68,65,61,64,65,63,62,62,62,67,62,62,61,66,69],
     20),
    ([2,2,3,3,2,4,4,4,4,4], 4),
    ([2,3,3], -1),
    ([1,1], 1),
    ([1,1,1,1], 2),
    ([1,1,1,1,1,1,1], 3),
    ([1,1,1,2,2,3,3,3,3], 4),
    ([5], -1),
    ([1,1,1,1,1,1,2,2,2,2,2], 4),
]

for i, (tasks, expected) in enumerate(tests, 1):
    result = minimumRounds(tasks)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )