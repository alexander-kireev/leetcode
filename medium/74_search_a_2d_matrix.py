## ALSO CORRECT BUT SUBOPTIMAL
# def searchMatrix(matrix, target):

#     firsts = []

#     for row in matrix:
#         firsts.append(row[0])

#     l = 0
#     r = len(firsts) - 1
    
#     smallest = firsts[0]
#     my_map = dict()


#     for i, num in enumerate(firsts):
#         my_map[num] = i

#     while l <= r:
#         mid = (l + r) // 2

#         if firsts[mid] == target:
#             return True
#         elif firsts[mid] < target:
#             smallest = firsts[mid]
#             l = mid + 1
#         elif firsts[mid] > target:
#             r = mid - 1


#     if not (smallest < target):
#         return False

#     row = matrix[my_map[smallest]]

#     l = 0
#     r = len(row) - 1

#     while l <= r:
#         mid = (l + r) // 2

#         if row[mid] == target:
#             return True
#         if row[mid] < target:
#             l = mid + 1
#         else:
#             r = mid - 1

#     return False


# CORRECT
def searchMatrix(matrix, target):

    l1 = 0
    r1 = len(matrix) - 1

    while l1 <= r1:
        mid1 = (l1 + r1) // 2

        row = matrix[mid1]

        if row[0] == target:
            return True

        if row[0] > target:
            r1 = mid1 - 1
            continue

        l1 = mid1 + 1

        if row[-1] < target:
            continue
        
        l2 = 0
        r2 = len(row) - 1

        while l2 <= r2:
            mid2 = (l2 + r2) // 2

            if row[mid2] == target:
                return True

            if row[mid2] < target:
                l2 = mid2 + 1
            elif row[mid2] > target:
                r2 = mid2 - 1
        
    return False

tests = [
    ([[1, 3, 5, 7],
      [10, 11, 16, 20],
      [23, 30, 34, 60]], 3, True),

    ([[1, 3, 5, 7],
      [10, 11, 16, 20],
      [23, 30, 34, 60]], 13, False),

    ([[1]], 1, True),
    ([[1]], 0, False),
    ([[1]], 2, False),
    ([[1, 3, 5, 7]], 7, True),
    ([[1, 3, 5, 7]], 4, False),
    ([[1], [3], [5], [7]], 5, True),
    ([[1], [3], [5], [7]], 6, False),
    ([[1, 2], [3, 4]], 1, True),
    ([[1, 2], [3, 4]], 4, True),
    ([[1, 2], [3, 4]], 5, False),
    ([[-10, -5], [-2, 0], [3, 8]], -2, True),
    ([[-10, -5], [-2, 0], [3, 8]], -3, False),
]

passed = 0

for i, (matrix, target, expected) in enumerate(tests, 1):
    result = searchMatrix(matrix, target)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Matrix:   {matrix}")
    print(f"  Target:   {target}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")