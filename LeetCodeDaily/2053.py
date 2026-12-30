"""
Kth Distinct String in an Array
"""

from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)

        counter = 0
        for s in arr:
            if freq[s] > 1:
                continue

            counter += 1

            if counter == k:
                return s

        return ""


if __name__ == "__main__":
    testCases = [
        (["d", "b", "c", "b", "c", "a"], 2, "a"),
        (["aaa", "aa", "a"], 1, "aaa"),
        (["a", "b", "a"], 3, ""),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().kthDistinct(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
