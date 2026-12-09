"""
Match Substring After Replacement
"""

from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m, n = len(s), len(sub)

        mappings_dict = defaultdict(set)
        for old, new in mappings:
            mappings_dict[old].add(new)

        for i in range(m - n + 1):
            possible = True

            for j in range(n):
                c1, c2 = s[i + j], sub[j]

                if c1 != c2 and c1 not in mappings_dict.get(c2, set()):
                    possible = False
                    break

            if possible:
                return True

        return False


if __name__ == "__main__":
    testCases = [
        ("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]], True),
        ("fooleetbar", "f00l", [["o", "0"]], False),
        (
            "Fool33tbaR",
            "leetd",
            [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
            True,
        ),
        (
            "eeeegeeeegeeeegeeeegeeeegeeeegeeeeg",
            "eeeee",
            [
                ["e", "a"],
                ["e", "b"],
                ["e", "c"],
                ["e", "d"],
                ["e", "f"],
                ["e", "h"],
                ["e", "i"],
                ["e", "j"],
                ["e", "k"],
                ["e", "l"],
                ["e", "m"],
                ["e", "n"],
                ["e", "o"],
                ["e", "p"],
                ["e", "q"],
                ["e", "r"],
                ["e", "s"],
                ["e", "t"],
                ["e", "u"],
                ["e", "v"],
                ["e", "w"],
                ["e", "x"],
                ["e", "y"],
                ["e", "z"],
                ["e", "0"],
                ["e", "1"],
                ["e", "2"],
                ["e", "3"],
                ["e", "4"],
                ["e", "5"],
                ["e", "6"],
                ["e", "7"],
                ["e", "8"],
                ["e", "9"],
                ["g", "a"],
                ["g", "b"],
                ["g", "c"],
                ["g", "d"],
                ["g", "f"],
                ["g", "h"],
                ["g", "i"],
                ["g", "j"],
                ["g", "k"],
                ["g", "l"],
                ["g", "m"],
                ["g", "n"],
                ["g", "o"],
                ["g", "p"],
                ["g", "q"],
                ["g", "r"],
                ["g", "s"],
                ["g", "t"],
                ["g", "u"],
                ["g", "v"],
                ["g", "w"],
                ["g", "x"],
                ["g", "y"],
                ["g", "z"],
                ["g", "0"],
                ["g", "1"],
                ["g", "2"],
                ["g", "3"],
                ["g", "4"],
                ["g", "5"],
                ["g", "6"],
                ["g", "7"],
                ["g", "8"],
                ["g", "9"],
            ],
            False,
        ),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().matchReplacement(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
