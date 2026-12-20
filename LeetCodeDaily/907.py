"""
Sum of Subarray Minimums
"""

# NSL: Next Smaller to Left
# NSR: Next Smaller to Right


class Solution:
    MOD = 1_000_000_007

    def sumSubarrayMins(self, arr: list[int]) -> int:
        """
        Approach: NSL and NSR
        TC: O(n)
        SC: O(n)
        """
        n = len(arr)

        def get_nsl() -> list[int]:
            nsl = [-1] * n
            stack: list[int] = []

            for i in range(n):
                while stack and arr[stack[-1]] >= arr[i]:
                    stack.pop()

                nsl[i] = -1 if not stack else stack[-1]

                stack.append(i)

            return nsl

        def get_nsr() -> list[int]:
            nsr = [n] * n
            stack: list[int] = []

            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] > arr[i]:
                    stack.pop()

                nsr[i] = n if not stack else stack[-1]

                stack.append(i)

            return nsr

        NSL = get_nsl()
        NSR = get_nsr()

        result = 0
        for i in range(n):
            left = i - NSL[i]
            right = NSR[i] - i

            contribution = arr[i] * left * right
            result = (result + contribution) % self.MOD

        return result

    def sumSubarrayMins1(self, arr: list[int]) -> int:
        """
        Approach: Brute Force
        TC: O(n^2)
        SC: O(1)
        """
        n = len(arr)
        result = 0

        for i in range(n):
            min_subarr_elemet = float("inf")
            for j in range(i, n):
                min_subarr_elemet = min(min_subarr_elemet, arr[j])
                result += min_subarr_elemet

        return result % self.MOD


if __name__ == "__main__":
    testCases = [
        ([3, 1, 2, 4], 17),
        ([11, 81, 94, 43, 3], 444),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().sumSubarrayMins(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
