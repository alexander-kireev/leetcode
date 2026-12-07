class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def cloneGraph(node):
    clones = dict()

    def dfs(node):

        if node is None:
            return None

        if node in clones:
            return clones[node]
        
        clone = Node(node.val)
        clones[node] = clone

        for n in node.neighbors:

            clone.neighbors.append(dfs(n))
            
        return clone

    return dfs(node)


def build_graph(adj_list):
    if not adj_list:
        return None

    nodes = [Node(i + 1) for i in range(len(adj_list))]

    for i, neighbors in enumerate(adj_list):
        nodes[i].neighbors = [nodes[j - 1] for j in neighbors]

    return nodes[0]


def inspect_graph(node):
    if node is None:
        return {}, set()

    graph = {}
    visited = set()
    stack = [node]

    while stack:
        cur = stack.pop()

        if cur in visited:
            continue

        visited.add(cur)
        graph[cur.val] = sorted(n.val for n in cur.neighbors)
        stack.extend(cur.neighbors)

    return graph, visited


tests = [
    [[2, 4], [1, 3], [2, 4], [1, 3]],
    [[]],
    [],
    [[2], [1]],
    [[2, 3], [1, 3], [1, 2]],
    [[2, 3, 4], [1], [1], [1]],
    [[2], [1, 3], [2, 4], [3]],
    [[2, 3, 4], [1, 3, 4], [1, 2, 4], [1, 2, 3]],
]

passed = 0

for i, adj_list in enumerate(tests, 1):
    original = build_graph(adj_list)
    cloned = cloneGraph(original)

    expected, original_nodes = inspect_graph(original)
    actual, cloned_nodes = inspect_graph(cloned)

    same_structure = expected == actual
    deep_copy = (
        not original_nodes.intersection(cloned_nodes)
        and len(original_nodes) == len(cloned_nodes)
    )

    success = same_structure and deep_copy
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {actual}")
    print(f"  Deep copy: {deep_copy}")
    print()

print(f"Passed: {passed}/{len(tests)}")