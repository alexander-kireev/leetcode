from collections import deque

def areSentencesSimilar(sentence1: str, sentence2: str) -> bool:
    s1 = sentence1.split(" ")
    s2 = sentence2.split(" ")

    s1 = deque(s1)
    s2 = deque(s2)

    while s1 and s2:

        if s1[0] == s2[0]:
            s1.popleft()
            s2.popleft()
        elif s1[-1] == s2[-1]:
            s1.pop()
            s2.pop()
        else:
            return False

    return True


tests = [
    ("My name is Haley", "My Haley", True),
    ("of", "A lot of words", False),
    ("Eating right now", "Eating", True),
    ("Luky", "Lucccky", False),
    ("Hello world", "Hello world", True),
    ("a b c d", "a d", True),
    ("a b c d", "a c", False),
    ("a b a", "a a", True),
    ("a b c", "b", False),
    ("a b", "x a b", True),
    ("a b", "a b x", True),
    ("a b c d e", "a c e", False),
]

for i, (s1, s2, expected) in enumerate(tests, 1):
    result = areSentencesSimilar(s1, s2)
    print(
        f"Test {i}: {'PASS' if result == expected else 'FAIL'}"
        f" | Expected: {expected} | Got: {result}"
    )