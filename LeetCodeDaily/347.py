"""
Top K Frequent Elements
"""

import heapq
from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1

        bucket = [[] for _ in range(n + 1)]

        for key, value in freq.items():
            bucket[value].append(key)

        result = []
        for i in range(n, 0, -1):
            if not bucket[i]:
                continue

            while len(bucket[i]) > 0 and k > 0:
                result.append(bucket[i].pop())
                k -= 1

            if k == 0:
                break

        return result

    def topKFrequent2(self, nums: list[int], k: int) -> list[int]:
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1

        heap = []
        for key, value in freq.items():
            heapq.heappush(heap, (value, key))

            if len(heap) > k:
                heapq.heappop(heap)

        result = []
        while heap:
            pair = heapq.heappop(heap)
            result.append(pair[1])

        return result

    def topKFrequent1(self, nums: list[int], k: int) -> list[int]:
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1

        freq = dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))

        result = []
        for key in freq:
            result.append(key)

            if len(result) == k:
                break

        return result


if __name__ == "__main__":
    testCases = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),
        ([1], 1, [1]),
        ([3, 0, 1, 0], 1, [0]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().topKFrequent(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
