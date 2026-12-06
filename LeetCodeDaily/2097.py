"""
Valid Arrangement of Pairs
"""

from collections import defaultdict

# Hierholzer's Algorithm


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)  # adjacency list: u -> [v, ...]
        diff = defaultdict(int)  # out-degree minus in-degree

        for u, v in pairs:
            graph[u].append(v)
            diff[u] += 1
            diff[v] -= 1

        # Start at the node with out - in == 1; otherwise any node works (circuit)
        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break

        # Iterative Hierholzer's algorithm
        path = []
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())  # consume an unused edge
            else:
                path.append(stack.pop())  # dead end: node is finalized

        path.reverse()  # nodes were collected in reverse order

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


if __name__ == "__main__":
    testCases = [
        ([[5, 1], [4, 5], [11, 9], [9, 4]], [[11, 9], [9, 4], [4, 5], [5, 1]]),
        ([[1, 3], [3, 2], [2, 1]], [[1, 3], [3, 2], [2, 1]]),
        ([[1, 2], [1, 3], [2, 1]], [[1, 2], [2, 1], [1, 3]]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().validArrangement(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
