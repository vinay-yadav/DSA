"""
Check if an Original String Exists Given Two Encoded Strings
"""


class Solution:
    def possiblyEquals1(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        dp = [[[-1 for _ in range(1999)] for _ in range(41)] for _ in range(41)]

        def solve(i, j, diff) -> bool:
            if i == n and j == m:
                return diff == 0

            if dp[i][j][diff + 999] != -1:
                return dp[i][j][diff + 999]

            # case: Digits in s1
            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and k < i + 3 and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if solve(k + 1, j, diff + num):
                        dp[i][j][diff + 999] = True
                        return True

                    k += 1

            # case: Digits in s2
            if j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and k < j + 3 and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if solve(i, k + 1, diff - num):
                        dp[i][j][diff + 999] = True
                        return True

                    k += 1

            # case: s1 has extra unmatched characters, consume a letter from s2
            if diff > 0 and j < m and s2[j].isalpha():
                if solve(i, j + 1, diff - 1):
                    dp[i][j][diff + 999]
                    return True

            # case: s2 has extra unmatched characters, consume a letter from s1
            if diff < 0 and i < n and s1[i].isalpha():
                if solve(i + 1, j, diff + 1):
                    dp[i][j][diff + 999]
                    return True

            # case: diff 0
            if diff == 0 and i < n and j < m and s1[i] == s2[j]:
                if solve(i + 1, j + 1, diff):
                    dp[i][j][diff + 999] = True
                    return True

            dp[i][j][diff + 999] = False
            return False

        return solve(0, 0, 0)


if __name__ == "__main__":
    testCases = [
        ("internationalization", "i18n", True),
        ("l123e", "44", True),
        ("a5b", "c5b", False),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().possiblyEquals(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
