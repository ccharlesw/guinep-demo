from shop import catalogue

VOUCHERS = {"WELCOME10": 0.10, "STAFF25": 0.25}


class Basket:
    def __init__(self) -> None:
        self.lines: dict[str, int] = {}
        self.voucher: str | None = None

    def add(self, sku: str, qty: int = 1) -> None:
        if qty < 1:
            raise ValueError("quantity must be at least 1")
        if not catalogue.in_stock(sku):
            raise ValueError(f"{sku} is out of stock")
        self.lines[sku] = self.lines.get(sku, 0) + qty

    def remove(self, sku: str) -> None:
        self.lines.pop(sku, None)

    def apply_voucher(self, code: str) -> None:
        if code not in VOUCHERS:
            raise ValueError(f"voucher {code} is not valid")
        self.voucher = code

    @property
    def count(self) -> int:
        return sum(self.lines.values())

    @property
    def total(self) -> float:
        subtotal = sum(catalogue.find(s)["price"] * q for s, q in self.lines.items())
        discount = VOUCHERS.get(self.voucher, 0) if self.voucher else 0
        return round(subtotal * (1 - discount), 2)
