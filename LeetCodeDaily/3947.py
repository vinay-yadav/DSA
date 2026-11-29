"""
Maximum Number of Items From Sale II
"""


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        cheapest_price = float("inf")

        freq = [0] * (n + 1)
        for f, p in items:
            freq[f] += 1
            cheapest_price = min(cheapest_price, p)

        factor_sum = [0] * (n + 1)
        for f in range(1, n + 1):
            for k in range(f, n + 1, f):
                factor_sum[f] += freq[k]

        units = []
        for f, p in items:
            cnt = factor_sum[f] - 1

            if cnt > 0 and p < 2 * cheapest_price:
                units.append((p, cnt))

        units.sort()

        result = 0
        for price, factor_count in units:
            k = min(factor_count, budget // price)
            budget -= k * price
            result += 2 * k

        result += budget // cheapest_price
        return result


if __name__ == "__main__":
    testCases = [
        ([[1, 6], [2, 4], [3, 5]], 19, 5),
        ([[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35, 7),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().maximumSaleItems(*inputs)  # type: ignore
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
