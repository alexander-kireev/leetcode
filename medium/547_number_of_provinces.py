def findCircleNum(isConnected):
    rows = len(isConnected)
    cols = len(isConnected[0])

    adj_list = dict()

    for row in range(rows):
        temp = []
        for col in range(cols):
            if row != col and isConnected[row][col] == 1:
                temp.append(col)
        adj_list[row] = temp

    provinces = 0
    cities = set(range(len(isConnected)))

    while cities:
        city = cities.pop()
        provinces += 1

        stack = adj_list[city]

        while stack:
            i = stack.pop()

            if i not in cities:
                continue

            cities.remove(i)

            for c in adj_list[i]:
                if c in cities:
                    stack.append(c)
                
    return provinces



    #     [1,1,0,0,1]
    #     [1,1,0,0,0]
    #     [0,0,1,1,0]
    #     [0,0,1,1,0]
    #     [1,0,0,0,1]







    pass


tests = [
    ([[1,1,0],
      [1,1,0],
      [0,0,1]], 2),

    ([[1,0,0],
      [0,1,0],
      [0,0,1]], 3),

    ([[1,1,0],
      [1,1,1],
      [0,1,1]], 1),

    ([[1]], 1),

    ([[1,1],
      [1,1]], 1),

    ([[1,0],
      [0,1]], 2),

    ([[1,1,0,0],
      [1,1,0,0],
      [0,0,1,1],
      [0,0,1,1]], 2),

    ([[1,0,0,1],
      [0,1,1,0],
      [0,1,1,1],
      [1,0,1,1]], 1),
]

passed = 0

for i, (matrix, expected) in enumerate(tests, 1):
    result = findCircleNum(matrix)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")