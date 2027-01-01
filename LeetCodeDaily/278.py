"""
First Bad Version
"""


# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool: ...


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n

        while lo <= hi:
            mid = (lo + hi) // 2

            if isBadVersion(mid):
                hi = mid - 1
            else:
                lo = mid + 1

        return lo


if __name__ == "__main__":
    testCases = [
        (5, 4),
        (1, 1),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().firstBadVersion(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
