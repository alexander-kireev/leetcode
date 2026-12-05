# DID NOT SOLVE!
def pacificAtlantic(heights):
    pass

tests = [   
    (
        [
            [1,2,2,3,5],
            [3,2,3,4,4],
            [2,4,5,3,1],
            [6,7,1,4,5],
            [5,1,1,2,4]
        ],
        [[0,4],[1,3],[1,4],[2,2],
         [3,0],[3,1],[4,0]]
    ),
    (
        [[1]],
        [[0,0]]
    ),
    (
        [[1,2,3]],
        [[0,0],[0,1],[0,2]]
    ),
    (
        [[1],[2],[3]],
        [[0,0],[1,0],[2,0]]
    ),
    (
        [[1,1],[1,1]],
        [[0,0],[0,1],[1,0],[1,1]]
    ),
    (
        [[1,2],[3,4]],
        [[0,1],[1,0],[1,1]]
    ),
    (
        [[3,2,1],[2,1,0],[1,0,0]],
        [[0,0],[0,1],[0,2],
         [1,0],[2,0]]
    )
]

passed = 0

for i, (heights, expected) in enumerate(tests, 1):
    result = pacificAtlantic(heights)
    success = sorted(result) == sorted(expected)
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {sorted(expected)}")
    print(f"  Actual:   {sorted(result)}")
    print()

print(f"Passed: {passed}/{len(tests)}")