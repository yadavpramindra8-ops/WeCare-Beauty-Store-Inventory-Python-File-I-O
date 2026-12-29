import sys


def read_products(file_path):
    """
    Reads product data from a text file and returns it as a list of dictionaries.
    Each product is a dictionary with keys: name, brand, quantity, cost_price, country.
    """
    products = []
    try:
        with open(file_path, 'r') as file:
            for number, line in enumerate(file, 1):
                if not line.strip():
                    continue  # Skip empty lines

                # strip() removes extra spaces and the newline from every value
                parts = [part.strip() for part in line.split(',')]

                try:
                    name, brand, quantity, cost_price, country = parts
                    products.append({
                        'name': name,
                        'brand': brand,
                        'quantity': int(quantity),
                        'cost_price': float(cost_price),
                        'country': country
                    })
                except ValueError:
                    print("Warning: line %d of %s is invalid and was skipped."
                          % (number, file_path))
    except FileNotFoundError:
        print("Error: The file %s was not found." % file_path)
    except OSError as e:
        print("An error occurred while reading the file: %s" % e)

    return products


def print_color(text, tag):
    """Prints in color inside IDLE, and as normal text anywhere else."""
    try:
        sys.stdout.shell.write(text + "\n", tag)
    except AttributeError:
        print(text)


# IDLE color names: "STRING" = green, "stdin" = black, "COMMENT" = red,
# "KEYWORD" = orange, "DEFINITION" = blue
HEADING_COLOR = "STRING"
ROW_COLOR = "stdin"


def display_products(products):
    """Displays product information as a neat table."""
    if not products:
        print("No products available.")
        return

    row = "%-5s%-24s%-18s%8s%13s   %-12s"
    heading = row % ('No.', 'Product Name', 'Brand', 'Qty', 'Price (Rs)', 'Country')
    line = "-" * len(heading)

    print("\nAvailable Products:")
    print_color(line, HEADING_COLOR)
    print_color(heading, HEADING_COLOR)
    print_color(line, HEADING_COLOR)

    for idx, product in enumerate(products, 1):
        selling_price = product['cost_price'] * 2  # 100% markup (double the cost)
        print_color(row % (
            idx,
            product['name'][:23],
            product['brand'][:17],
            product['quantity'],
            "%.2f" % selling_price,
            product['country']
        ), ROW_COLOR)

    print_color(line, HEADING_COLOR)
