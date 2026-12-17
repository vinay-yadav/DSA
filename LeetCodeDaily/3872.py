"""
Longest Arithmetic Sequence After Changing At Most One Element
"""


class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        result = 3

        temp_len = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                temp_len += 1
            else:
                temp_len = 2

            result = max(result, min(temp_len + 1, n))

        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 == 1:
                continue

            d = gap // 2
            if nums[i] - nums[i - 1] == d:
                continue

            left = 1
            j = i - 1
            while j >= 1 and nums[j] - nums[j - 1] == d:
                left += 1
                j -= 1

            right = 1
            j = i + 1
            while j + 1 < n and nums[j + 1] - nums[j] == d:
                right += 1
                j += 1

            result = max(result, left + right + 1)

        return result


if __name__ == "__main__":
    testCases = [
        ([9, 7, 5, 10, 1], 5),
        ([1, 2, 6, 7], 3),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().longestArithmetic(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
