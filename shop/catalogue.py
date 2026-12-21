PRODUCTS = {
    "tea": {"name": "Green tea", "price": 3.50, "stock": 40},
    "mug": {"name": "Blue mug", "price": 8.00, "stock": 12},
    "cake": {"name": "Lemon cake", "price": 4.25, "stock": 0},
}


def find(sku: str) -> dict:
    if sku not in PRODUCTS:
        raise KeyError(f"unknown product: {sku}")
    return PRODUCTS[sku]


def in_stock(sku: str) -> bool:
    return find(sku)["stock"] > 0
