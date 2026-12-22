"""
Minimum Deletions for At Most K Distinct Characters
"""

import heapq
from collections import Counter, defaultdict


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        """
        Approach: Min-heap
        TC: O(n + d log d), d = distinct characters
        SC: O(d)
        """

        min_heap = list(Counter(s).values())
        heapq.heapify(min_heap)

        deletion_required = 0
        while len(min_heap) > k:
            deletion_required += heapq.heappop(min_heap)

        return deletion_required

    def minDeletion1(self, s: str, k: int) -> int:
        """
        Approach: Frequency-Dict
        TC: O(n^2)
        SC: O(n)
        """

        alpha_freq = defaultdict(int)

        for character in s:
            alpha_freq[character] += 1

        def find_lowest_frequency() -> str:
            min_value = 20
            min_key = ""

            for key, value in alpha_freq.items():
                if value < min_value:
                    min_value = value
                    min_key = key

            return min_key

        deletion_required = 0
        while len(alpha_freq) > k:
            # find character with lowest frequency
            key = find_lowest_frequency()

            # decrement its frequency
            alpha_freq[key] -= 1

            # if frequency == 0; delete key from dict
            if alpha_freq[key] == 0:
                del alpha_freq[key]

            # increment deletion_required by 1
            deletion_required += 1

        return deletion_required


if __name__ == "__main__":
    testCases = [
        ("abc", 2, 1),
        ("aabb", 2, 0),
        ("yyyzz", 1, 2),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().minDeletion(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
