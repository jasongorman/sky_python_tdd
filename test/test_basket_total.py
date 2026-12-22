import unittest

from src.basket import Basket
from src.item import Item


class TestBasketTotal(unittest.TestCase):
    def test_total_of_empty_basket(self):
        basket = Basket([])
        self.assertEqual(basket.total(), 0)  # add assertion here

    def test_total_of_single_item(self):
        basket = Basket([Item(price=9.99, quantity=1)])
        self.assertEqual(basket.total(), 9.99)

if __name__ == '__main__':
    unittest.main()
