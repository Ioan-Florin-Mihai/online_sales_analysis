"""Coșul de cumpărături al clientului."""


class Cart:
    """Coș în care fiecare element reprezintă o bucată din produs."""

    def __init__(self):
        self.cart_items = []

    def add_product(self, product):
        """Adaugă un produs în coș."""
        self.cart_items.append(product)

    def calculate_total(self):
        """Returnează suma de plată."""
        return sum(product.price for product in self.cart_items)

    def display_cart(self):
        """Afișează produsele din coș."""
        print("Produse în coș:")
        for product in self.cart_items:
            print(f"- {product.name}: {product.price:.2f} RON")