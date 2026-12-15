
def findLengthOfShortestSubarray(arr):
    longest_valid = 1
    n = len(arr)

    # check from front
    cur = 1
    for i in range(n - 1):
        if arr[i] <= arr[i + 1]:
            cur += 1
        else:
            break
    longest_valid = max(longest_valid, cur)
    
    
    # check from back
    cur = 1
    for i in range(n - 1, 0, -1):
        if arr[i] >= arr[i - 1]:
            cur += 1
        else:
            break

    longest_valid = max(longest_valid, cur)

    # check from both ends
    l = 0
    r = n - 1
    cur = 1
    while l < r and arr[l] <= arr[r]:
        cur += 1

        # good case
        if arr[l] <= arr[r]:

            left_diff = -1
            right_diff = -1
            longest_valid = max(longest_valid, cur)

            # do we have enough space to move left?
            if l + 1 != r and arr[l] <= arr[l + 1] and arr[l + 1] <= arr[r]:
                left_diff = arr[l + 1] - arr[l]

            # do we have enough space to move right?
            if r - 1 != l and arr[r] >= arr[r - 1] and arr[r - 1] >= arr[l]:
                right_diff = arr[r] - arr[r - 1]

            if left_diff == -1 and right_diff == -1:
                break


            if left_diff == -1:
                r -= 1
            elif right_diff == -1:
                l += 1
            else:
                
                if arr[l + 1] < arr[r - 1]:
                    l += 1
                else:
                    r -= 1

        else:
            longest_valid = max(longest_valid, cur)
            break

    return n - longest_valid

    
tests = [
    ([1, 2, 2, 1, 1, 1, 1, 3], 2),
    ([1,2,3,10,4,2,3,5], 3),
    ([5,4,3,2,1], 4),
    ([1,2,3], 0),
    ([1], 0),
    ([1,1,1,1], 0),
    ([1,2,3,0,4,5], 1),
    ([1,2,3,4,0], 1),
    ([5,1,2,3,4], 1),
    ([1,2,3,1,2,3], 2), # 1,2,3  1,2,3,4,5   2   1,1 //        3 5 1 2    [11,30] [100,5] [32] [31,1]
    ([2,2,2,1,1,1], 3),
    (list(range(100000)), 0),
]

passed = 0

for i, (arr, expected) in enumerate(tests, 1):
    result = findLengthOfShortestSubarray(arr.copy())
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {arr[:20]}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")