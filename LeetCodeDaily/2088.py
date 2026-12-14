"""
Count Fertile Pyramids in a Land
"""


class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        upright_grid = [row[:] for row in reversed(grid)]
        inverted_grid = [row[:] for row in grid]

        return self.count_inverted_pyramids(
            upright_grid
        ) + self.count_inverted_pyramids(inverted_grid)

    def count_inverted_pyramids(self, grid) -> int:
        m, n = len(grid), len(grid[0])

        result = 0

        for i in range(1, m):
            for j in range(1, n - 1):
                if grid[i][j] and grid[i - 1][j]:
                    grid[i][j] = min(grid[i - 1][j - 1], grid[i - 1][j + 1]) + 1
                    result += grid[i][j] - 1

        return result


if __name__ == "__main__":
    testCases = [
        ([[0, 1, 1, 0], [1, 1, 1, 1]], 2),
        ([[1, 1, 1], [1, 1, 1]], 2),
        ([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]], 13),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().countPyramids(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
