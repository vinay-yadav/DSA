"""
Replace All Digits with Characters
"""


class Solution:
    def replaceDigits(self, s: str) -> str:
        characters = list(s)

        for idx in range(0, len(s) - 1, 2):
            character, num = characters[idx], int(characters[idx + 1])
            characters[idx + 1] = chr(ord(character) + num)

        return "".join(characters)


if __name__ == "__main__":
    testCases = [
        ("a1c1e1", "abcdef"),
        ("a1b2c3d4e", "abbdcfdhe"),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().replaceDigits(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
