"""
Toggle Light Bulbs
"""


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_status = [0] * 101

        for bulb in bulbs:
            bulb_status[bulb] ^= 1

        return [idx for idx in range(1, 101) if bulb_status[idx]]


if __name__ == "__main__":
    testCases = [
        ([10, 30, 20, 10], [20, 30]),
        ([100, 100], []),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().toggleLightBulbs(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
