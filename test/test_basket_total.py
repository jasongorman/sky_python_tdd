import unittest

from src.basket import Basket


class TestBasketTotal(unittest.TestCase):
    def test_total_of_empty_basket(self):
        basket = Basket([])
        self.assertEqual(basket.total(), 0)  # add assertion here


if __name__ == '__main__':
    unittest.main()
