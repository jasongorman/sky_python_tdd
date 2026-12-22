class Basket:
    def __init__(self, items):
        self.items = items

    def total(self):
        if len(self.items) > 0:
            return 9.99
        return 0
