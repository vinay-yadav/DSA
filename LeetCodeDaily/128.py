"""
Longest Consecutive Sequence
"""

"""
Approach:
    1. Put all numbers in a set, which removes duplicates and gives fast lookups.
    2. For each value in the set, skip it if num - 1 is present.
    3. Otherwise, count upward while the next value exists.
    4. Keep the maximum length seen.
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """
        TC: O(n)
        SC: O(n)
        """
        nums_set = set(nums)

        longest_consecutive_length = 0
        for num in nums_set:
            # Only walk from the start of a run; other values get counted by that walk
            if num - 1 in nums_set:
                continue

            length = 1
            # Count upward through consecutive values
            while num + length in nums_set:
                length += 1

            longest_consecutive_length = max(longest_consecutive_length, length)

        return longest_consecutive_length

    def longestConsecutive1(self, nums: list[int]) -> int:
        """
        TC: O(n^2)
        SC: O(n)
        """
        nums_set = set(nums)

        longest_consecutive_length = 0

        for num in nums:
            right_count = 0
            temp_num = num
            while temp_num + 1 in nums_set:
                right_count += 1
                temp_num += 1

            left_count = 0
            temp_num = num
            while temp_num - 1 in nums_set:
                left_count += 1
                temp_num -= 1

            longest_consecutive_length = max(
                longest_consecutive_length, left_count + right_count + 1
            )

        return longest_consecutive_length


if __name__ == "__main__":
    testCases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),
        ([10], 1),
        ([10, 20, 30], 1),
        ([], 0),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().longestConsecutive(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
