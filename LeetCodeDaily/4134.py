"""
K-Step Array Simulation
"""


class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        while k > 0:
            updated = nums[::]
            self.perform_operations(n, nums, updated)
            nums = updated
            k -= 1

        return nums

    def perform_operations(self, n, nums, updated):
        for idx in range(n):
            if idx > 0 and nums[idx] > nums[idx - 1]:
                updated[idx] += 1

            if idx < n - 1 and nums[idx] <= nums[idx + 1]:
                updated[idx] -= 1


if __name__ == "__main__":
    testCases = [
        ([3, 1, 2, 4, 2], 1, [3, 0, 2, 5, 2]),
        ([1, 1, 2, 2], 2, [-1, -1, 2, 2]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().simulateArray(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
