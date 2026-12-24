"""
Bulb Switcher
"""


class Solution:
    def bulbSwitch(self, n: int) -> int:
        i, j = 0, n

        result = 0
        while i <= j:
            mid = (i + j) // 2

            if mid * mid <= n:
                result = mid
                i = mid + 1
            else:
                j = mid - 1

        return result


if __name__ == "__main__":
    testCases = [
        (0, 0),
        (1, 1),
        (3, 1),
        (10, 3),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().bulbSwitch(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
