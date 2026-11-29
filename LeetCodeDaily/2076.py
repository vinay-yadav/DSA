"""
Process Restricted Friend Requests
"""


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:

        parent = [*range(n)]
        rank = [0] * n

        def find_parent(node) -> int:
            if parent[node] == node:
                return node

            parent[node] = find_parent(parent[node])
            return parent[node]

        def union(u, v) -> None:
            u_parent, v_parent = find_parent(u), find_parent(v)

            if u_parent == v_parent:
                return

            if rank[u_parent] > rank[v_parent]:
                parent[v_parent] = u_parent
            elif rank[u_parent] < rank[v_parent]:
                parent[u_parent] = v_parent
            else:
                parent[u_parent] = v_parent
                rank[v_parent] += 1

        result = []
        for u, v in requests:
            can_be_friends = True
            _u, _v = find_parent(u), find_parent(v)

            if _u != _v:
                for x, y in restrictions:
                    _x, _y = find_parent(x), find_parent(y)

                    if (_u == _x and _v == _y) or (_u == _y and _v == _x):
                        can_be_friends = False
                        break

            if can_be_friends:
                union(u, v)

            result.append(can_be_friends)

        return result


if __name__ == "__main__":
    testCases = [
        (3, [[0, 1]], [[0, 2], [2, 1]], [True, False]),
        (3, [[0, 1]], [[1, 2], [0, 2]], [True, False]),
        (
            5,
            [[0, 1], [1, 2], [2, 3]],
            [[0, 4], [1, 2], [3, 1], [3, 4]],
            [True, False, True, False],
        ),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().friendRequests(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
