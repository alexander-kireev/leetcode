class Cashier:

    def __init__(self, n, discount, products, prices):
        self.discount = discount
        self.n = n
        self.customer_num = 0

        self.products = dict()

        for i in range(len(products)):
            self.products[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.customer_num += 1
        discount = 0

        if self.customer_num % self.n == 0:
            discount = self.discount

        bill = 0

        for i in range(len(product)):
            bill += self.products[product[i]] * amount[i]

        return bill * ((100 - discount) / 100)


cashier = Cashier(
    3, 20,
    [1, 2, 3, 4, 5],
    [100, 200, 300, 400, 500]
)

tests = [
    ([1, 2], [1, 2], 500.0),
    ([3], [2], 600.0),
    ([1, 5], [1, 2], 880.0),
    ([4], [3], 1200.0),
    ([2, 3], [2, 1], 700.0),
    ([5], [4], 1600.0),
    ([1], [1], 100.0),
    ([2], [1], 200.0),
    ([3, 4], [1, 1], 560.0),
]

passed = 0

for i, (product, amount, expected) in enumerate(tests, 1):
    result = cashier.getBill(product, amount)
    success = result is not None and abs(result - expected) < 1e-5
    passed += success

    print(f"Test {i}: {'PASS' if success else 'FAIL'}")
    print(f"  Expected: {expected}")
    print(f"  Actual:   {result}")
    print()

print(f"Passed: {passed}/{len(tests)}")