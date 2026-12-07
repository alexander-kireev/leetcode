def canFinish(numCourses, prerequisites):
    adj_list = dict()

    for course, pre in prerequisites:
        if course not in adj_list:
            adj_list[course] = set()

        adj_list[course].add(pre)

    completed = set()

    def dfs(node, seen):
        if node in completed:
            return True

        if node not in adj_list:
            return True

        nodes = adj_list[node]

        for n in nodes:
            if n in seen:
                return False

            seen.add(n)

            if not dfs(n, seen):
                return False
            
            seen.remove(n)
            
        completed.add(n)
        return True

    for course in adj_list:
        if not dfs(course, {course}):
            return False


    return True


tests = [
    (7, [[1,0],[0,3],[0,2],[3,2],[2,5],[4,5],[5,6],[2,4]], True),
    (8, [[1,0], [2,6],[1,7],[6,4],[7,0],[0,5]], True),
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (1, [], True),
    (3, [[1, 0], [2, 1]], True),
    (3, [[1, 0], [2, 1], [0, 2]], False),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (5, [[1, 0], [3, 2], [2, 3]], False),
    (5, [], True),
    (3, [[0, 0]], False),
    (5, [[1, 0], [2, 1], [3, 2], [4, 3]], True),
    (5, [[1, 0], [2, 1], [1, 2], [4, 3]], False),
]

passed = 0

for i, (n, prerequisites, expected) in enumerate(tests, 1):
    result = canFinish(n, prerequisites)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")