"""
Minimum Number of Food Buckets to Feed the Hamsters
"""


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        food_count = 0

        idx = 0
        while idx < n:
            if hamsters[idx] == ".":
                idx += 1
                continue

            if idx + 1 < n and hamsters[idx + 1] == ".":
                food_count += 1
                idx += 3
            elif idx - 1 >= 0 and hamsters[idx - 1] == ".":
                food_count += 1
                idx += 1
            else:
                return -1

        return food_count


if __name__ == "__main__":
    testCases = [
        ("H..H", 2),
        (".H.H.", 1),
        (".HHH.", -1),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minimumBuckets(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
