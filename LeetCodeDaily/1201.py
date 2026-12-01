"""
Ugly Number III
"""

from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, b, c)

        def count_ugly_numbers(num) -> int:
            result = num // a + num // b + num // c
            result -= num // ab
            result -= num // bc
            result -= num // ac
            result += num // abc
            return result

        i, j = 1, 2 * 1_000_000_000
        result = 2 * 1_000_000_000
        while i <= j:
            mid = i + (j - i) // 2

            if count_ugly_numbers(mid) >= n:
                result = mid
                j = mid - 1

            else:
                i = mid + 1

        return result

    def nthUglyNumber1(self, n: int, a: int, b: int, c: int) -> int:
        """
        Brute Force
        TC: O(10 ^ 9)
        SC: O(1)
        """
        count = 0
        for num in range(1, 1_000_000_001):
            if num % a == 0 or num % b == 0 or num % c == 0:
                count += 1

            if count == n:
                return num

        return -1


if __name__ == "__main__":
    testCases = [
        (3, 2, 3, 5, 4),
        (4, 2, 3, 4, 6),
        (5, 2, 11, 13, 10),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().nthUglyNumber(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
