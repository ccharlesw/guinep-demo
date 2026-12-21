def pay(total: float, method: str) -> dict:
    if total <= 0:
        raise ValueError("nothing to pay")
    if method not in {"card", "voucher", "paypal", "gift card"}:
        raise ValueError(f"unsupported payment method: {method}")
    return {"status": "paid", "amount": total, "method": method, "receipt": f"R-{int(total * 100)}"}


GIFT_CARDS = {"GC-100": 20.00}


def pay_with_gift_card(total: float, code: str) -> dict:
    """Use the gift card balance first, then charge the rest to card."""
    balance = GIFT_CARDS.get(code, 0)
    used = min(balance, total)
    GIFT_CARDS[code] = balance - used
    return {"status": "paid", "gift_card": used, "card": round(total - balance, 2)}
