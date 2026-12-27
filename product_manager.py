"""Gestionarea produselor disponibile în magazin."""


class ProductManager:
    """Păstrează lista produselor disponibile."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Adaugă un produs în listă."""
        self.products.append(product)

    def display_products(self):
        """Afișează toate produsele."""
        for product in self.products:
            product.display_info()

    def display_total_value(self):
        """Afișează valoarea totală a inventarului."""
        total = sum(product.price * product.quantity for product in self.products)
        print(f"Valoarea totală a inventarului: {total:.2f} RON")