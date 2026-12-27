"""Programul principal al magazinului online."""

import random

from cart import Cart
from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop", 3499.99, 5))
    manager.add_product(Product("Mouse", 89.50, 40))
    manager.add_product(Product("Tastatură", 159.00, 15))
    manager.add_product(Product("Monitor", 999.00, 8))
    manager.add_product(Product("Cameră web", 219.90, 10))

    manager.remove_product("Cameră web")

    print("Produse disponibile:")
    manager.display_products()
    manager.display_total_value()

    cart = Cart()
    for product in random.sample(manager.products, 3):
        cart.add_product(product)

    cart.display_cart()
    print(f"Total de plată: {cart.calculate_total():.2f} RON")


if __name__ == "__main__":
    main()