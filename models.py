"""Classes for the small shop inventory system (Member A: data and classes)."""

import json


class Product:
    """A single product sold in the shop."""

    def __init__(self, product_id, name, price, stock, min_stock=5):
        """Create a product.

        Args:
            product_id (str): unique ID such as "P001".
            name (str): product name.
            price (float): price per unit.
            stock (int): units currently in stock.
            min_stock (int): at or below this level we raise a restock alert.
        """
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.min_stock = min_stock

    def sell(self, quantity):
        """Remove `quantity` units from stock.

        Returns:
            bool: True if the sale succeeded, False if the quantity is
            invalid or there is not enough stock.
        """
        if quantity <= 0 or quantity > self.stock:
            return False
        self.stock -= quantity
        return True

    def restock(self, quantity):
        """Add `quantity` units to stock and return the new stock level."""
        if quantity > 0:
            self.stock += quantity
        return self.stock

    def needs_restock(self):
        """Return True when stock has fallen to the alert level or below."""
        return self.stock <= self.min_stock

    def to_dict(self):
        """Convert the product to a plain dictionary (for saving as JSON)."""
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "stock": self.stock,
            "min_stock": self.min_stock,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a Product from a dictionary made by to_dict()."""
        return cls(data["product_id"], data["name"], data["price"],
                   data["stock"], data["min_stock"])


class Inventory:
    """The shop's stock room: holds many Product objects and the sales log."""

    def __init__(self):
        """Start with no products and no sales."""
        # dict: lookup by product ID is fast, which suits a stock list.
        self.products = {}
        # list of tuples: sales are only added in order, and a record
        # never changes once made, so a tuple fits each entry.
        self.sales = []

    def add_product(self, product):
        """Add a Product. Return False if its ID is already used."""
        if product.product_id in self.products:
            return False
        self.products[product.product_id] = product
        return True

    def get_product(self, product_id):
        """Return the Product with this ID, or None if it does not exist."""
        return self.products.get(product_id)

    def sell_product(self, product_id, quantity, total_price):
        """Sell units of a product and record the sale.

        Returns:
            bool: True if the sale was recorded, False otherwise.
        """
        product = self.get_product(product_id)
        if product is None:
            return False
        if product.sell(quantity):
            self.sales.append((product_id, product.name, quantity, total_price))
            return True
        return False

    def low_stock_products(self):
        """Return a list of products that need restocking."""
        low = []
        for product in self.products.values():
            if product.needs_restock():
                low.append(product)
        return low

    def total_revenue(self):
        """Return the total money earned from all recorded sales."""
        total = 0.0
        for sale in self.sales:
            total += sale[3]
        return round(total, 2)

    def save(self, filename):
        """Save products and sales to a JSON file. Return True on success."""
        data = {
            "products": [p.to_dict() for p in self.products.values()],
            "sales": [list(s) for s in self.sales],
        }
        try:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
            return True
        except OSError:
            return False

    def load(self, filename):
        """Load data from a JSON file. Return True if it was loaded."""
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
            self.products = {}
            for item in data["products"]:
                product = Product.from_dict(item)
                self.products[product.product_id] = product
            self.sales = [tuple(s) for s in data["sales"]]
            return True
        except (OSError, json.JSONDecodeError, KeyError, TypeError):
            return False
