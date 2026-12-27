"""Modelul unui produs din magazinul online."""


class Product:
    """Produs cu nume, preț și cantitate în stoc."""

    def __init__(self, name, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Prețul și cantitatea nu pot fi negative.")
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Afișează informațiile despre produs."""
        print(f"- {self.name}: {self.price:.2f} RON, {self.quantity} bucăți")

    def update_quantity(self, quantity):
        """Setează noua cantitate din stoc."""
        if quantity < 0:
            raise ValueError("Cantitatea nu poate fi negativă.")
        self.quantity = quantity