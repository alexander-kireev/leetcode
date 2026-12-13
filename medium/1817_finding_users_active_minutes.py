def findingUsersActiveMinutes(logs, k):
    user_minutes = dict()

    for log in logs:
        user = log[0]
        minute = log[1]

        if user not in user_minutes:
            user_minutes[user] = set()

        user_minutes[user].add(minute)

    answer = [0] * k

    for minutes in user_minutes.values():
        answer[len(minutes) - 1] += 1 

    return answer


tests = [
    ([[0,5],[1,2],[0,2],[0,5],[1,3]], 5, [0,2,0,0,0]),
    ([[1,1],[2,2],[2,3]], 4, [1,1,0,0]),
    ([[1,5]], 1, [1]),
    ([[1,5],[1,5],[1,5]], 3, [1,0,0]),
    ([[1,1],[2,1],[3,1]], 3, [3,0,0]),
    ([[1,1],[1,2],[1,3]], 3, [0,0,1]),
    ([[0,1],[0,2],[1,1],[2,1],[2,2],[2,3]], 3, [1,1,1]),
    ([[10,5],[10,6],[20,5],[20,6]], 2, [0,2]),
]

passed = 0

for i, (logs, k, expected) in enumerate(tests, 1):
    result = findingUsersActiveMinutes(logs, k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")