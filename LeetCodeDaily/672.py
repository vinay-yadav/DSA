"""
Bulb Switcher II
"""


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)

        if presses == 0:
            return 1

        if presses == 1:
            arr = [2, 3, 4]
            return arr[n - 1]

        if presses == 2:
            arr = [2, 4, 7]
            return arr[n - 1]

        arr = [2, 4, 8]
        return arr[n - 1]


if __name__ == "__main__":
    testCases = [
        (1, 1, 2),
        (2, 1, 3),
        (3, 1, 4),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().flipLights(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
