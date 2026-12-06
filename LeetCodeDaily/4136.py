"""
Minimum Operations to Make Array Palindromic
"""

from collections import defaultdict, deque


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)

        adj = defaultdict(set)
        for idx in range(n // 2):
            u, v = nums[idx], nums[n - idx - 1]
            if u != v:
                adj[u].add(v)
                adj[v].add(u)

        visited = set()
        operations = 0

        for key in adj:
            if key in visited:
                continue

            q = deque([key])
            visited.add(key)

            while q:
                curr = q.popleft()

                for neigh in adj[curr]:
                    if neigh not in visited:
                        visited.add(neigh)
                        operations += 1
                        q.append(neigh)

        return operations


if __name__ == "__main__":
    testCases = [
        ([1, 2, 3, 3, 1, 3], 2),
        ([1, 2, 3, 4, 5], 2),
        ([3, 4, 3], 0),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minOperations(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
