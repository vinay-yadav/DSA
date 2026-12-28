"""
Minimum Lights to Illuminate a Road
"""


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        # Determine visible positions
        visible = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            visible[i] = active > 0

        # Greedily install additional bulbs
        ans = 0

        for i in range(n):
            if not visible[i]:
                pos = min(n - 1, i + 1)
                ans += 1

                l = max(0, pos - 1)
                r = min(n - 1, pos + 1)

                for j in range(l, r + 1):
                    visible[j] = True

        return ans


if __name__ == "__main__":
    testCases = [
        ([0, 0, 0, 0], 2),
        ([0, 0, 0, 2, 0], 1),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minLights(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
