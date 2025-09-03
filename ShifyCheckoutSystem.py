import math
from random import randint, shuffle  # Removed invalid 'list' import
from typing import List, Optional, Tuple

class Product:
    def __init__(self, name: str, price: float, weight: float):
        self.name = name
        self.price = price
        self.weight = weight

class Cart:
    def __init__(self, items, discount_strategy=None, shipping_strategy=None):
        self.items: list[Product] = items
        self.discount_strategy = discount_strategy
        self.shipping_strategy = shipping_strategy

    def add_item(self, item: Product):
        self.items.append(item)

    def subtotal(self):
        return sum(item.price for item in self.items)  

    def total_weight(self):
        return sum(item.weight for item in self.items)

    def set_discount_strategy(self, strategy):
        self.discount_strategy = strategy

    def set_shipping_strategy(self, strategy):
        self.shipping_strategy = strategy

    def final_total(self):
        total = self.subtotal()
        if self.discount_strategy:
            total = self.discount_strategy.apply(total)
        if self.shipping_strategy:
            total += self.shipping_strategy.calculate_cost(self.total_weight())  # Fixed to add shipping cost
        return round(total, 2)

class DiscountStrategy:
    def apply(self, price: float):
        raise NotImplementedError
    
class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage: float):
        self.percentage = percentage

    def apply(self, price: float):
        return round(price - (price * self.percentage / 100), 2)

class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, price: float):
        return round(price - self.amount, 2)

class ShippingStrategy:
    def calculate_cost(self, weight: float):
        raise NotImplementedError
    
class StandardShipping(ShippingStrategy):
    def calculate_cost(self, weight: float) -> float:  # Fixed method signature
        return round(5 + (weight * 1.25), 2)  # Fixed implementation

class ExpressShipping(ShippingStrategy):
    def calculate_cost(self, weight: float) -> float:  # Fixed method signature
        return round(10 + (weight * 2.5), 2)  # Fixed implementation

class FreeShipping(ShippingStrategy):
    def calculate_cost(self, weight: float) -> float:  # Fixed method signature
        return 0.00  # Fixed implementation








