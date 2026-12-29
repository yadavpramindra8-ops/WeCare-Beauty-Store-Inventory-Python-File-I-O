from read import read_products, display_products
from write import write_products, generate_sales_invoice, generate_restock_invoice
from operations import process_sale, process_restock, find_product_by_name

PRODUCTS_FILE = "products.txt"


def ask_text(prompt):
    """Ask until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def ask_positive(prompt, number_type=int):
    """Ask until the user types a number greater than zero."""
    while True:
        try:
            value = number_type(input(prompt).strip())
            if 0 < value < float("inf"):
                return value
        except ValueError:
            pass
        print("Invalid input. Please enter a number greater than 0.")


def ask_product(products, action):
    """Return (index, name) of a product, or None when the user types 'done'."""
    while True:
        name = ask_text("\nEnter product name to %s (or 'done' to finish): " % action)
        if name.lower() == "done":
            return None

        index = find_product_by_name(products, name)
        if index is not None:
            return index, name
        print("Product not found. Please check the spelling.")


def main_menu():
    print("\n*** WeCare Store Menu ***")
    print("1. Display Products")
    print("2. Sell")
    print("3. Buy/Restock")
    print("4. Exit")

    while True:
        choice = input("Enter your choice (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            return choice
        print("Invalid choice. Please enter a number between 1 and 4.")


def sell_products(products):
    display_products(products)
    items = []
    total = 0
    customer_name = ask_text("\nEnter customer name: ")

    while True:
        selected = ask_product(products, "sell")
        if selected is None:
            break
        index, name = selected
        quantity = ask_positive("Enter quantity to sell: ")

        products, item, item_total = process_sale(products, index, quantity, customer_name)
        if item:
            items.append(item)
            total += item_total
            print("\nSold: %d %s (+%d free, Buy 3 Get 1)" % (quantity, name, item["free"]))
            print("Item Price: Rs %.2f" % item_total)
            print("Bill so far: Rs %.2f" % total)

    if items:
        # Save stock first, so it is kept even if the invoice fails
        write_products(PRODUCTS_FILE, products)
        generate_sales_invoice(customer_name, items, total, print_to_console=True)
        print("\nSale completed successfully!")
    else:
        print("\nNo products were sold.")
    return products


def restock_products(products):
    display_products(products)
    items = []
    total = 0
    supplier_name = ask_text("\nEnter supplier name: ")

    while True:
        selected = ask_product(products, "restock")
        if selected is None:
            break
        index, name = selected
        quantity = ask_positive("Enter quantity to restock: ")
        cost_price = ask_positive("Enter new cost price: ", float)

        products, item, item_total = process_restock(
            products, index, quantity, cost_price, supplier_name
        )
        if item:
            items.append(item)
            total += item_total
            print("\nRestocked: %d %s" % (quantity, name))
            print("Item Cost: Rs %.2f" % item_total)
            print("Total so far: Rs %.2f" % total)

    if items:
        write_products(PRODUCTS_FILE, products)
        generate_restock_invoice(supplier_name, items, total, print_to_console=True)
        print("\nRestock completed successfully!")
    else:
        print("\nNo products were restocked.")
    return products


def main():
    try:
        products = read_products(PRODUCTS_FILE)
    except FileNotFoundError:
        print("Error: %s was not found." % PRODUCTS_FILE)
        return

    try:
        while True:
            choice = main_menu()
            if choice == "1":
                display_products(products)
            elif choice == "2":
                products = sell_products(products)
            elif choice == "3":
                products = restock_products(products)
            else:
                break
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed. Any unfinished transaction was not saved.")

    print("\nThank you for using the WeCare Skin Care Product System!")


if __name__ == "__main__":
    main()
