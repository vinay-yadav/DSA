"""
Sum of Subarray Ranges
"""


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def get_minimum_subarray_sum():
            stack = []

            NSL = [-1] * n
            for i in range(n):
                while stack and nums[stack[-1]] >= nums[i]:
                    stack.pop()

                NSL[i] = -1 if not stack else stack[-1]

                stack.append(i)

            stack.clear()

            NSR = [n] * n
            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] > nums[i]:
                    stack.pop()

                NSR[i] = n if not stack else stack[-1]

                stack.append(i)

            min_subarray_sum = 0
            for i in range(n):
                left = i - NSL[i]
                right = NSR[i] - i
                min_subarray_sum += nums[i] * left * right

            return min_subarray_sum

        def get_maximum_subarray_sum():
            stack = []

            NGL = [-1] * n
            for i in range(n):
                while stack and nums[stack[-1]] <= nums[i]:
                    stack.pop()

                NGL[i] = -1 if not stack else stack[-1]

                stack.append(i)

            stack.clear()

            NGR = [n] * n
            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] < nums[i]:
                    stack.pop()

                NGR[i] = n if not stack else stack[-1]

                stack.append(i)

            max_subarray_sum = 0
            for i in range(n):
                left = i - NGL[i]
                right = NGR[i] - i
                max_subarray_sum += nums[i] * left * right

            return max_subarray_sum

        return get_maximum_subarray_sum() - get_minimum_subarray_sum()

    def subArrayRanges1(self, nums: list[int]) -> int:
        """
        Approach: Brute Force
        TC: O(n^2)
        SC: O(1)
        """
        n = len(nums)

        range_sum = 0
        for i in range(n):
            range_min = range_max = nums[i]

            for j in range(i, n):
                range_min = min(range_min, nums[j])
                range_max = max(range_max, nums[j])

                range_sum += range_max - range_min

        return range_sum


if __name__ == "__main__":
    testCases = [
        ([1, 2, 3], 4),
        ([1, 3, 3], 4),
        ([4, -2, -3, 4, 1], 59),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().subArrayRanges(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
