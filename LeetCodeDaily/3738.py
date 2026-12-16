"""
Longest Non-Decreasing Subarray After Replacing at Most One Element
"""


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        prefix, suffix = [1] * n, [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                prefix[i] = prefix[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suffix[i] = suffix[i + 1] + 1

        longest_subarray = max(prefix)

        for i in range(n):
            left = prefix[i - 1] if i > 0 else 0
            right = suffix[i + 1] if i < n - 1 else 0

            if 0 < i < n - 1 and nums[i - 1] > nums[i + 1]:
                # neighbours can't sit side by side, so no value at i
                # can join the two runs: extend only the longer side
                total = max(left, right) + 1
            else:
                # runs can be joined through i (or i is an edge)
                total = left + right + 1

            longest_subarray = max(longest_subarray, total)

        return longest_subarray


if __name__ == "__main__":
    testCases = [
        ([1, 2, 3, 1, 2], 4),
        ([2, 2, 2, 2, 2], 5),
        ([1, 2, 5, 3, 4], 5),
        ([5, 1, 2, 3], 4),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().longestSubarray(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
