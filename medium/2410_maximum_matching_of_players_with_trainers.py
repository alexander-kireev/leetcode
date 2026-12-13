def matchPlayersAndTrainers(players, trainers):
    players.sort()
    trainers.sort()

    matches = 0

    t = 0
    p = 0

    while t < len(trainers) and p < len(players):

        if trainers[t] < players[p]:
            t += 1
            continue

        matches += 1
        t += 1
        p += 1
        
    return matches

tests = [
    ([4,7,9], [8,2,5,8], 2),
    ([1,1,1], [10], 1),
    ([5,6,7], [1,2,3], 0),
    ([1,2,3], [1,2,3], 3),
    ([3,2,1], [3,2,1], 3),
    ([5], [5], 1),
    ([6], [5], 0),
    ([2,2,2], [2,2], 2),
    ([1,5,10], [2,6,20], 3),
    ([3,4,5], [1,2,3,4], 2),
    ([10,1,2], [2,3], 2),
]

passed = 0

for i, (players, trainers, expected) in enumerate(tests, 1):
    result = matchPlayersAndTrainers(players, trainers)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")