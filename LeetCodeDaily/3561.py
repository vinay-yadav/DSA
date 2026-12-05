"""
Resulting String After Adjacent Removals
"""


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack and self.are_adjacent_letters(stack[-1], ch):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)

    @staticmethod
    def are_adjacent_letters(char1: str, char2: str) -> bool:
        return abs(ord(char1) - ord(char2)) in {1, 25}


if __name__ == "__main__":
    testCases = [
        ("abc", "c"),
        ("adcb", ""),
        ("zadb", "db"),
        ("eacbf", "eaf"),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().resultingString(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
