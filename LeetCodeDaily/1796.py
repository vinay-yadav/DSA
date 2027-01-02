"""
Second Largest Digit in a String
"""


class Solution:
    def secondHighest(self, s: str) -> int:
        digit_frequency = [0] * 10

        for character in s:
            if character.isdigit():
                digit_frequency[int(character)] += 1

        count = 0
        for idx in range(9, -1, -1):
            if digit_frequency[idx] == 0:
                continue

            count += 1

            if count == 2:
                return idx

        return -1


if __name__ == "__main__":
    testCases = [
        ("dfa12321afd", 2),
        ("abc1111", -1),
        ("sjhtz8344", 4),
        ("ck077", 0),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().secondHighest(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
