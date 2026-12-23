"""
Total Appeal of A String
"""


class Solution:
    def appealSum(self, s: str) -> int:
        """
        Approach: Brute Force
        TC: O(n)
        SC: O(k), k = k distinct characters
        """
        n = len(s)

        last_seen = {}

        total_appeal_sum = 0
        for idx, character in enumerate(s):
            end = n - idx
            if character in last_seen:
                start = idx - last_seen[character]
            else:
                start = idx + 1

            last_seen[character] = idx

            total_appeal_sum += start * end

        return total_appeal_sum

    def appealSum1(self, s: str) -> int:
        """
        Approach: Brute Force
        TC: O(n ^ 2)
        SC: O(1)
        """
        n = len(s)

        total_appeal_sum = 0
        for i in range(n):
            character_set = set()

            for j in range(i, n):
                character_set.add(s[j])

                total_appeal_sum += len(character_set)

        return total_appeal_sum


if __name__ == "__main__":
    testCases = [
        ("abc", 10),
        ("abbca", 28),
        ("code", 20),
        ("ktttt", 19),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().appealSum(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
