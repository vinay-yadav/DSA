"""
Find All Groups of Farmland
"""

from collections import deque


class Solution:
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue

                r1, c1 = i, j
                r2, c2 = -1, -1

                r2, c2 = self.bfs(land, i, j, -1, -1, m, n)

                result.append([r1, c1, r2, c2])

        return result

    def bfs(self, land, i, j, r, c, m, n):
        q = deque([(i, j)])
        land[i][j] = 0

        while q:
            p1, p2 = q.popleft()
            r = max(p1, r)
            c = max(p2, c)

            for u, v in self.directions:
                x, y = p1 + u, p2 + v

                if x >= 0 and y >= 0 and x < m and y < n and land[x][y] == 1:
                    land[x][y] = 0
                    q.append((x, y))

        return r, c

    def dfs(self, land, i, j, r, c, m, n) -> tuple:
        land[i][j] = 0

        r = max(r, i)
        c = max(c, j)

        for u, v in self.directions:
            x, y = i + u, j + v

            if x >= 0 and y >= 0 and x < m and y < n and land[x][y] == 1:
                r_, c_ = self.dfs(land, x, y, r, c, m, n)
                r = max(r_, r)
                c = max(c_, c)

        return r, c


if __name__ == "__main__":
    testCases = [
        ([[1, 0, 0], [0, 1, 1], [0, 1, 1]], [[0, 0, 0, 0], [1, 1, 2, 2]]),
        ([[1, 1], [1, 1]], [[0, 0, 1, 1]]),
        ([[0]], []),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().findFarmland(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
