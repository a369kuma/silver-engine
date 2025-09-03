import unittest
from ShifyCheckoutSystem import (
    Product, Cart, PercentageDiscount, FixedAmountDiscount,
    StandardShipping, ExpressShipping, FreeShipping
)

class TestShifyCheckoutSystem(unittest.TestCase):
    def test_product_initialization(self):
        product = Product(name="Laptop", price=1000.0, weight=2.5)
        self.assertEqual(product.name, "Laptop")
        self.assertEqual(product.price, 1000.0)
        self.assertEqual(product.weight, 2.5)

    def test_cart_initialization(self):
        product1 = Product(name="Laptop", price=1000.0, weight=2.5)
        product2 = Product(name="Mouse", price=50.0, weight=0.2)
        cart = Cart(items=[product1, product2])
        self.assertEqual(len(cart.items), 2)
        self.assertEqual(cart.items[0].name, "Laptop")
        self.assertEqual(cart.items[1].name, "Mouse")

    def test_add_item_to_cart(self):
        product1 = Product(name="Laptop", price=1000.0, weight=2.5)
        product2 = Product(name="Mouse", price=50.0, weight=0.2)
        cart = Cart(items=[product1])
        cart.add_item(product2)
        self.assertEqual(len(cart.items), 2)
        self.assertEqual(cart.items[1].name, "Mouse")

    def test_cart_subtotal(self):
        product1 = Product(name="Laptop", price=1000.0, weight=2.5)
        product2 = Product(name="Mouse", price=50.0, weight=0.2)
        cart = Cart(items=[product1, product2])
        self.assertAlmostEqual(cart.subtotal(), 1050.0)

    def test_cart_subtotal_empty(self):
        cart = Cart(items=[])
        self.assertAlmostEqual(cart.subtotal(), 0.0)

    def test_total_weight(self):
        product1 = Product(name="Laptop", price=1000.0, weight=2.5)
        product2 = Product(name="Mouse", price=50.0, weight=0.2)
        cart = Cart(items=[product1, product2])
        self.assertAlmostEqual(cart.total_weight(), 2.7)

    def test_percentage_discount(self):
        discount = PercentageDiscount(percentage=10)
        self.assertAlmostEqual(discount.apply(1000.0), 900.0)

    def test_fixed_amount_discount(self):
        discount = FixedAmountDiscount(amount=100)
        self.assertAlmostEqual(discount.apply(1000.0), 900.0)

    def test_standard_shipping(self):
        shipping = StandardShipping()
        self.assertAlmostEqual(shipping.calculate_cost(10), 17.5)

    def test_express_shipping(self):
        shipping = ExpressShipping()
        self.assertAlmostEqual(shipping.calculate_cost(10), 35.0)

    def test_free_shipping(self):
        shipping = FreeShipping()
        self.assertAlmostEqual(shipping.calculate_cost(10), 0.0)

    def test_cart_with_discount_and_shipping(self):
        product1 = Product(name="Laptop", price=1000.0, weight=2.5)
        product2 = Product(name="Mouse", price=50.0, weight=0.2)
        cart = Cart(items=[product1, product2])
        cart.set_discount_strategy(PercentageDiscount(10))
        cart.set_shipping_strategy(StandardShipping())
        # Updated expected value to include shipping cost after discount
        self.assertAlmostEqual(cart.final_total(), 953.38)

if __name__ == "__main__":
    unittest.main()
