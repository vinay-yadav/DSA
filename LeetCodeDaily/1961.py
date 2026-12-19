"""
Check If String Is a Prefix of Array
"""


class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pos = 0
        for word in words:
            if s[pos : pos + len(word)] != word:
                return False

            pos += len(word)
            if pos == len(s):
                return True

        return False

    def isPrefixString1(self, s: str, words: list[str]) -> bool:
        for idx in range(len(words)):
            if "".join(words[: idx + 1]) == s:
                return True

        return False


if __name__ == "__main__":
    testCases = [
        ("iloveleetcode", ["i", "love", "leetcode", "apples"], True),
        ("iloveleetcode", ["apples", "i", "love", "leetcode"], False),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().isPrefixString(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
