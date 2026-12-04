"""
First Matching Character From Both Ends
"""


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for idx in range(n // 2 + 1):
            if s[idx] == s[n - idx - 1]:
                return idx

        return -1

    def firstMatchingIndex1(self, s: str) -> int:
        n = len(s)

        for idx, char in enumerate(s):
            if char == s[n - idx - 1]:
                return idx

        return -1


if __name__ == "__main__":
    testCases = [
        ("abcacbd", 1),
        ("abc", 1),
        ("abcdab", -1),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().firstMatchingIndex(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
