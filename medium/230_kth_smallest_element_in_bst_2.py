from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def kthSmallest(root, k):
    nums = []

    def dfs(root):
        if root is None:
            return

        dfs(root.left)
        nums.append(root.val)
        dfs(root.right)

    dfs(root)
    return nums[k - 1]

tests = [
    ([3, 1, 4, None, 2], 1, 1),
    ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ([1], 1, 1),
    ([2, 1, 3], 2, 2),
    ([2, 1, 3], 3, 3),
    ([5, 4, None, 3, None, 2, None, 1], 4, 4),
    ([1, None, 2, None, 3, None, 4], 3, 3),
    ([0, -3, 5, -5, -1, 2, 8], 2, -3),
    ([10, 5, 15, 2, 7, 12, 20], 7, 20),
]


def build_tree(values):
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1

    return root


passed = 0

for i, (values, k, expected) in enumerate(tests, 1):
    result = kthSmallest(build_tree(values), k)
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")

print(f"\nPassed: {passed}/{len(tests)}")