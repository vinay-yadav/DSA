"""
Replace Elements in an Array
"""


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = {num: idx for idx, num in enumerate(nums)}

        for old, new in operations:
            if old not in nums_dict:
                continue

            nums_dict[new] = nums_dict.pop(old)

        for val, idx in nums_dict.items():
            nums[idx] = val

        return nums


if __name__ == "__main__":
    testCases = [
        ([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]], [3, 2, 7, 1]),
        ([1, 2], [[1, 3], [2, 1], [3, 2]], [2, 1]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().arrayChange(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
