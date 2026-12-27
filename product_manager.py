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

    def remove_product(self, name):
        """Elimină produsul cu numele dat."""
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(f"Produs eliminat: {product.name}")
                return
        print(f"Produsul {name} nu există.")