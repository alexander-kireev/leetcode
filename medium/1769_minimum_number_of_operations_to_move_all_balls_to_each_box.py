def minOperations(boxes: str) -> list[int]:
    balls_on_right = 0
    right = 0

    for i, box in enumerate(boxes):
        if box == "1":
            right += i
            balls_on_right += 1

    left = 0
    balls_on_left = 0
    output = []

    for i, box in enumerate(boxes):
        if box == "1":
            balls_on_right -= 1
            right -= i

        to_move_from_right = right - (balls_on_right * i)
        to_move_from_left = (balls_on_left * i) - left
        moves = to_move_from_left + to_move_from_right
        output.append(moves)

        if box == "1":
            balls_on_left += 1
            left += i
    
    return output
    


tests = [
    ("110", [1, 1, 3]),
    ("001011", [11, 8, 5, 4, 3, 4]),
    ("10101", [6, 5, 4, 5, 6]),
    ("1111", [6, 4, 4, 6]),
    ("10000", [0, 1, 2, 3, 4]),
    ("00001", [4, 3, 2, 1, 0]),
    ("0000", [0, 0, 0, 0]),
    ("1", [0]),
    ("0", [0]),
    ("11", [1, 1]),
]

for i, (boxes, expected) in enumerate(tests, 1):
    result = minOperations(boxes)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )