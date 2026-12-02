"""
Smallest String With Swaps
"""

from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        characters = list(s)

        parent = list(range(n))
        rank = [0] * n

        def find(node):
            if parent[node] != node:
                parent[node] = find(parent[node])

            return parent[node]

        def union(x, y):
            parent_x = find(x)
            parent_y = find(y)

            if parent_x == parent_y:
                return

            if rank[parent_x] > rank[parent_y]:
                parent[parent_y] = parent_x
            elif rank[parent_x] < rank[parent_y]:
                parent[parent_x] = parent_y
            else:
                parent[parent_y] = parent_x
                rank[parent_x] += 1

        for u, v in pairs:
            union(u, v)

        group = defaultdict(list)
        for index in range(n):
            root = find(index)
            group[root].append(index)

        for value in group.values():
            chars = []
            for index in value:
                chars.append(s[index])

            chars.sort()

            for i in range(len(value)):
                idx = value[i]
                characters[idx] = chars[i]

        return "".join(characters)


if __name__ == "__main__":
    testCases = [
        ("dcab", [[0, 3], [1, 2]], "bacd"),
        ("dcab", [[0, 3], [1, 2], [0, 2]], "abcd"),
        ("cba", [[0, 1], [1, 2]], "abc"),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().smallestStringWithSwaps(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
