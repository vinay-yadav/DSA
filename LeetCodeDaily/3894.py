"""
Traffic Signal Color
"""


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"

        if timer == 30:
            return "Orange"

        if 30 < timer <= 90:
            return "Red"

        return "Invalid"


if __name__ == "__main__":
    testCases = [
        (60, "Red"),
        (5, "Invalid"),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().trafficSignal(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
