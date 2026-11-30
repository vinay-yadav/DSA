"""
Apply Discount Every n Orders
"""


class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.count = 0
        self.discount = (100 - discount) / 100
        self.products = {}

        for product, price in zip(products, prices):
            self.products[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1

        bill = 0
        for p, amt in zip(product, amount):
            bill += self.products[p] * amt

        if self.count != self.n:
            return bill

        self.count = 0
        return bill * self.discount


if __name__ == "__main__":

    # design problem
    def run(ops, args):
        obj, out = None, []
        for op, a in zip(ops, args):
            if op == "Cashier":
                obj = Cashier(*a)
                out.append(None)
            else:
                out.append(getattr(obj, op)(*a))
        return out

    testCases = [
        (
            [
                "Cashier",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
                "getBill",
            ],
            [
                [3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100]],
                [[1, 2], [1, 2]],
                [[3, 7], [10, 10]],
                [[1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
                [[4], [10]],
                [[7, 3], [10, 10]],
                [[7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
                [[2, 3, 5], [5, 3, 2]],
            ],
            [None, 500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0],
        ),
    ]

    for i, (ops, args, expected) in enumerate(testCases, 1):
        got = run(ops, args)
        print(f"Example {i}: {'PASS' if got == expected else 'FAIL'}")
        print("  expected:", expected)
        print("  got:     ", got)
