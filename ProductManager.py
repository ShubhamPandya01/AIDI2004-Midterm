class ProductManager:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price):
        self.products[name] = price

    def get_price(self, name):
        return self.products.get(name)