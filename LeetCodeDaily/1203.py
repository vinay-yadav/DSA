"""
Sort Items by Groups Respecting Dependencies
"""

from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        for idx in range(n):
            if group[idx] == -1:
                group[idx] = m
                m += 1

        items_adj = defaultdict(list)
        group_adj = defaultdict(list)
        items_indegree = [0] * n
        group_indegre = [0] * m

        for idx, dependencies in enumerate(beforeItems):
            for dep in dependencies:
                items_adj[dep].append(idx)
                items_indegree[idx] += 1

                if group[idx] != group[dep]:
                    group_adj[group[dep]].append(group[idx])
                    group_indegre[group[idx]] += 1

        item_order = self.topological_sort(items_indegree, items_adj)
        group_order = self.topological_sort(group_indegre, group_adj)

        # Cycle in items or groups -> no valid ordering
        if len(item_order) != n or len(group_order) != m:
            return []

        group_items = defaultdict(list)
        for item in item_order:
            group_items[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(group_items[g])

        return result

    def topological_sort(self, indegree: list, ajd: dict) -> list:
        order = []
        q = deque()
        for idx, degree in enumerate(indegree):
            if degree == 0:
                q.append(idx)

        while q:
            curr = q.popleft()
            order.append(curr)

            for nxt in ajd[curr]:
                indegree[nxt] -= 1

                if indegree[nxt] == 0:
                    q.append(nxt)

        return order


if __name__ == "__main__":
    testCases = [
        (
            8,
            2,
            [-1, -1, 1, 0, 0, 1, 0, -1],
            [[], [6], [5], [6], [3, 6], [], [], []],
            [6, 3, 4, 5, 2, 0, 7, 1],
        ),
        (8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []], []),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().sortItems(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
