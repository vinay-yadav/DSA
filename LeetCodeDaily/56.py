"""
Merge Intervals
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0][:]]

        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)  # extend, don't overwrite
            else:
                merged.append([start, end])

        return merged

    def merge1(self, intervals: list[list[int]]) -> list[list[int]]:
        n = len(intervals)
        sorted_intervals = sorted(intervals, key=lambda x: x[0])

        merged_intervals = []

        begin = cur_end = -1
        for idx in range(n):
            if begin == -1 and cur_end == -1:
                begin, cur_end = sorted_intervals[idx]
                continue

            start, end = sorted_intervals[idx]
            if cur_end >= start:
                cur_end = max(cur_end, end)
            else:
                merged_intervals.append([begin, cur_end])
                begin, cur_end = start, end

        if cur_end != -1:
            merged_intervals.append([begin, cur_end])

        return merged_intervals


if __name__ == "__main__":
    testCases = [
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[4, 7], [1, 4]], [[1, 7]]),
        ([[1, 4], [3, 9], [7, 12]], [[1, 12]]),
        ([[1, 10], [2, 3], [4, 5]], [[1, 10]]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().merge(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
