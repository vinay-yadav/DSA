"""
Minimum Cost to Divide Array Into Subarrays
"""

# New Prefix Sum Approach


class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        nums_prefix = [0] * (n + 1)
        cost_prefix = [0] * (n + 1)

        for i in range(n):
            nums_prefix[i + 1] = nums_prefix[i] + nums[i]
            cost_prefix[i + 1] = cost_prefix[i] + cost[i]

        dp = [-1] * 1001

        def solve(l) -> int:
            if l == n:
                return 0

            if dp[l] != -1:
                return dp[l]

            best = float("inf")

            cost_before_start = cost_prefix[l]
            remaining_cost_sum = cost_prefix[-1] - cost_before_start

            for r in range(l, n):
                subarr_cost_sum = cost_prefix[r + 1] - cost_before_start

                curr_subarr_cost = (nums_prefix[r + 1] * subarr_cost_sum) + (
                    k * remaining_cost_sum
                )

                best = min(best, curr_subarr_cost + solve(r + 1))

            dp[l] = best

            return best

        return solve(0)

    def minimumCost1(self, nums: list[int], cost: list[int], k: int) -> int:
        """
        Brute Force
        TC: O(n^3)
        SC: O(n)
        """
        n = len(nums)
        nums_prefix = [0] * (n + 1)
        cost_prefix = [0] * (n + 1)

        for i in range(n):
            nums_prefix[i + 1] = nums_prefix[i] + nums[i]
            cost_prefix[i + 1] = cost_prefix[i] + cost[i]

        def solve(l, i) -> int:
            if l == n:
                return 0

            best = float("inf")

            for r in range(l, n):
                subarr_cost_sum = cost_prefix[r + 1] - cost_prefix[l]

                curr_sub_cost = (nums_prefix[r + 1] + k * i) * subarr_cost_sum

                best = min(best, curr_sub_cost + solve(r + 1, i + 1))

            return best

        return solve(0, 1)


if __name__ == "__main__":
    testCases = [
        ([3, 1, 4], [4, 6, 6], 1, 110),
        ([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7, 985),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minimumCost(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
