class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.price_map = dict(zip(products, prices))
        self.order_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.order_count += 1
        subtotal = sum(
            self.price_map[prod_id] * qty
            for prod_id, qty in zip(product, amount)
        )

        if self.order_count % self.n == 0:
            return float(subtotal * self.discount_factor)
        return float(subtotal)