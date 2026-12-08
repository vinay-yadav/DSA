"""
Minimum Average Difference
"""


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        """
        TC: O(n)
        SC: O(1)
        """
        n = len(nums)
        total_sum = sum(nums)

        min_diff = float("inf")
        ans = 0
        accumulated_sum = 0

        for idx, num in enumerate(nums):
            accumulated_sum += num

            left_avg = accumulated_sum // (idx + 1)

            right_elements = n - idx - 1
            right_sum = total_sum - accumulated_sum
            right_avg = right_sum // right_elements if right_elements else 0

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                ans = idx

        return ans

    def minimumAverageDifference1(self, nums: list[int]) -> int:
        """
        TC: O(n)
        SC: O(n)
        """
        n = len(nums)

        prefix = [0] * n
        prefix[0] = nums[0]
        for idx in range(1, n):
            prefix[idx] = nums[idx] + prefix[idx - 1]

        def get_range_sum_avg(i, j):
            if i > j:
                return 0

            range_sum = prefix[j]

            if i != 0:
                range_sum -= prefix[i - 1]

            count = j - i + 1

            return range_sum // count

        min_diff = float("inf")
        ans = 0
        for idx in range(n):
            left = get_range_sum_avg(0, idx)
            right = get_range_sum_avg(idx + 1, n - 1)

            diff = abs(left - right)

            if diff < min_diff:
                min_diff = diff
                ans = idx

        return ans


if __name__ == "__main__":
    testCases = [
        ([2, 5, 3, 9, 5, 3], 3),
        ([0], 0),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minimumAverageDifference(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
