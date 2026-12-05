from collections import deque

def findRepeatedDnaSequences(s):
    output = []
    counts = dict()
    d = deque()

    for r in range(len(s)):
        d.append(s[r])

        if r >= 9:
            dna = "".join(list(d))
            counts[dna] = counts.get(dna, 0) + 1

            d.popleft()

    for dna in counts:
        if counts[dna] > 1:
            output.append(dna)

    return output


tests = [
    ("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT",
     ["AAAAACCCCC", "CCCCCAAAAA"]),

    ("AAAAAAAAAAAAA", ["AAAAAAAAAA"]),
    ("AAAAAAAAAA", []),
    ("AAAAAAAAAAA", ["AAAAAAAAAA"]),
    ("ACGT", []),
    ("ACGTACGTAC", []),

    ("ACGTACGTACGTACGTACGT",
     ["ACGTACGTAC", "CGTACGTACG",
      "GTACGTACGT", "TACGTACGTA"]),

    ("A" * 10000, ["AAAAAAAAAA"]),
]

for i, (s, expected) in enumerate(tests, 1):
    result = findRepeatedDnaSequences(s)
    success = sorted(result) == sorted(expected)

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")