from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isValidBST(root):
    nums = []

    def dfs(root):
        if root is None:
            return

        dfs(root.left)
        nums.append(root.val)
        dfs(root.right)

    dfs(root)

    for i in range(1, len(nums)):
        if nums[i - 1] >= nums[i]:
            return False

    return True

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


tests = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([1], True),
    ([2, 2, 2], False),
    ([5, 4, 6, None, None, 3, 7], False),
    ([10, 5, 15, None, None, 6, 20], False),
    ([10, 5, 15, 2, 7, 12, 20], True),
    ([1, None, 2, None, 3], True),
    ([3, 2, None, 1], True),
    ([0, -1, 1], True),
    ([2, 1, 3, None, None, 2, 4], False),
    ([-2147483648], True),
]

passed = 0

for i, (values, expected) in enumerate(tests, 1):
    result = isValidBST(build_tree(values))
    success = result == expected
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Input:    {values}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")