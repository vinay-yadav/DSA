"""
Maximum Product of Three Elements After One Replacement
"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        m1 = m2 = float("-inf")
        for num in nums:
            num = abs(num)

            if num > m1:
                m2 = m1
                m1 = num
            elif num > m2:
                m2 = num

        return m1 * m2 * 1_000_00


if __name__ == "__main__":
    testCases = [
        ([-5, 7, 0], 3500000),
        ([-4, -2, -1, -3], 1200000),
        ([0, 10, 0], 0),
        ([-4, -3, 2, 1], 1200000),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().maxProduct(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
