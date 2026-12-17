"""Small Shop Inventory System - menu and user interface (Member C: interface).

Run with:  python main.py
"""

import logic
from models import Product, Inventory

DATA_FILE = "shop_data.json"


def ask(prompt, validator, error_message):
    """Keep asking until `validator` accepts the input, then return the value."""
    while True:
        value = validator(input(prompt))
        if value is not None:
            return value
        print(f"  ! {error_message}")


def load_sample_data(inventory):
    """Fill an empty inventory with a few example products."""
    samples = [
        Product("P001", "Mineral Water", 3.0, 50, 10),
        Product("P002", "Instant Noodles", 2.5, 8, 10),
        Product("P003", "Notebook", 4.0, 0, 5),
    ]
    for product in samples:
        inventory.add_product(product)


def print_products(products):
    """Print a list of products as an aligned table."""
    if not products:
        print("  (nothing to show)")
        return
    print(f"{'ID':<8}{'Name':<20}{'Price':>9}{'Stock':>8}   Status")
    print("-" * 60)
    for p in products:
        status = logic.stock_status(p.stock, p.min_stock)
        print(f"{p.product_id:<8}{p.name:<20}{p.price:>9.2f}{p.stock:>8}   {status}")


def add_product_ui(inventory):
    """Ask for product details and add the product."""
    product_id = ask("Product ID: ", logic.validate_text,
                     "ID cannot be empty.").upper()
    if inventory.get_product(product_id) is not None:
        print("  ! That ID already exists.")
        return
    name = ask("Name: ", logic.validate_text, "Name cannot be empty.")
    price = ask("Price: ", logic.validate_price, "Enter a positive number.")
    stock = ask("Starting stock: ", lambda t: logic.validate_int(t, 0),
                "Enter a whole number, 0 or more.")
    inventory.add_product(Product(product_id, name, price, stock))
    print(f"  Added {name}.")


def sell_ui(inventory):
    """Sell a product and show the receipt."""
    product_id = ask("Product ID: ", logic.validate_text,
                     "ID cannot be empty.").upper()
    product = inventory.get_product(product_id)
    if product is None:
        print("  ! Product not found.")
        return
    quantity = ask("Quantity: ", lambda t: logic.validate_int(t, 1),
                   "Enter a whole number, 1 or more.")
    total = logic.calculate_total(product.price, quantity)
    if inventory.sell_product(product_id, quantity, total):
        print(f"  Sold {quantity} x {product.name}. Total to pay: {total:.2f}")
        if product.needs_restock():
            print(f"  ALERT: {product.name} is low (stock {product.stock}).")
    else:
        print(f"  ! Not enough stock (only {product.stock} left).")


def restock_ui(inventory):
    """Add stock to an existing product."""
    product_id = ask("Product ID: ", logic.validate_text,
                     "ID cannot be empty.").upper()
    product = inventory.get_product(product_id)
    if product is None:
        print("  ! Product not found.")
        return
    quantity = ask("Units to add: ", lambda t: logic.validate_int(t, 1),
                   "Enter a whole number, 1 or more.")
    print(f"  New stock of {product.name}: {product.restock(quantity)}")


def search_ui(inventory):
    """Search products by part of the name."""
    keyword = ask("Search name: ", logic.validate_text, "Type something.")
    print_products(logic.find_by_name(inventory.products.values(), keyword))


def sales_history_ui(inventory):
    """Print all recorded sales and the total revenue."""
    if not inventory.sales:
        print("  No sales yet.")
        return
    print(f"{'ID':<8}{'Name':<20}{'Qty':>6}{'Total':>10}")
    print("-" * 44)
    for product_id, name, quantity, total in inventory.sales:
        print(f"{product_id:<8}{name:<20}{quantity:>6}{total:>10.2f}")
    print(f"Total revenue: {inventory.total_revenue():.2f}")


def show_menu():
    """Print the main menu."""
    print("\n=== Small Shop Inventory ===")
    print("1. Show all products")
    print("2. Add product")
    print("3. Sell product")
    print("4. Restock product")
    print("5. Search by name")
    print("6. Low-stock alerts")
    print("7. Sales history")
    print("0. Save and exit")


def main():
    """Load data, then run the menu loop until the user exits."""
    inventory = Inventory()
    if not inventory.load(DATA_FILE):
        load_sample_data(inventory)

    running = True
    while running:
        show_menu()
        choice = input("Choose: ").strip()
        match choice:
            case "1":
                print_products(list(inventory.products.values()))
            case "2":
                add_product_ui(inventory)
            case "3":
                sell_ui(inventory)
            case "4":
                restock_ui(inventory)
            case "5":
                search_ui(inventory)
            case "6":
                print_products(inventory.low_stock_products())
            case "7":
                sales_history_ui(inventory)
            case "0":
                if inventory.save(DATA_FILE):
                    print("Data saved. Goodbye!")
                else:
                    print("Could not save data. Goodbye!")
                running = False
            case _:
                print("  ! Please choose a number from the menu.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped.")
