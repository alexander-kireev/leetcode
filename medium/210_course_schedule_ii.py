def findOrder(numCourses, prerequisites):
    adj_list = dict()

    for course, pre in prerequisites:
        if course not in adj_list:
            adj_list[course] = set()

        adj_list[course].add(pre)

    completed = set()
    order = []

    def dfs(node, seen):
        if node in completed:
            return True

        if node in adj_list:
            nodes = adj_list[node]

            for n in nodes:
                if n in seen:
                    return False

                seen.add(n)

                if not dfs(n, seen):
                    return False
                
                seen.remove(n)
            
        completed.add(node)
        order.append(node)
        return True

    for course in range(numCourses):
        if not dfs(course, {course}):
            return []

            


    return order

 


def validate(result, n, prerequisites, possible):
    if not possible:
        return result == []

    if len(result) != n or set(result) != set(range(n)):
        return False

    positions = {course: i for i, course in enumerate(result)}

    return all(
        positions[pre] < positions[course]
        for course, pre in prerequisites
    )


tests = [
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (1, [], True),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (5, [], True),
    (3, [[0, 0]], False),
    (5, [[1, 0], [3, 2], [2, 3]], False),
    (5, [[1, 0], [2, 1], [3, 2], [4, 3]], True),
    (6, [[1, 0], [3, 2], [5, 4]], True),
    (4, [[1, 0], [2, 1], [3, 2], [0, 3]], False),
]

passed = 0

for i, (n, prerequisites, possible) in enumerate(tests, 1):
    result = findOrder(n, prerequisites)
    success = validate(result, n, prerequisites, possible)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {'Valid ordering' if possible else '[]'}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")