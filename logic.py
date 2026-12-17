"""Helper functions: validation and calculations (Member B: logic)."""


def validate_text(text):
    """Return the text without spaces around it, or None if it is empty."""
    cleaned = text.strip()
    if cleaned == "":
        return None
    return cleaned


def validate_int(text, minimum=0):
    """Convert text to an int that is at least `minimum`.

    Returns:
        int or None: None when the text is not a whole number or too small.
    """
    try:
        value = int(text)
    except ValueError:
        return None
    if value < minimum:
        return None
    return value


def validate_price(text):
    """Convert text to a positive float price, or None if invalid."""
    try:
        value = float(text)
    except ValueError:
        return None
    if value <= 0:
        return None
    return round(value, 2)


def calculate_total(unit_price, quantity):
    """Return the price to pay, with a discount for bigger purchases."""
    subtotal = unit_price * quantity
    # Bulk discount tiers: encourage customers to buy more at once.
    if quantity >= 20:
        rate = 0.10
    elif quantity >= 10:
        rate = 0.05
    else:
        rate = 0.0
    return round(subtotal * (1 - rate), 2)


def stock_status(stock, min_stock):
    """Return a short label describing how healthy the stock level is."""
    if stock == 0:
        return "OUT OF STOCK"
    elif stock <= min_stock:
        return "LOW - restock"
    else:
        return "OK"


def find_by_name(products, keyword):
    """Return all products whose name contains `keyword` (ignoring case)."""
    matches = []
    for product in products:
        if keyword.lower() in product.name.lower():
            matches.append(product)
    return matches
