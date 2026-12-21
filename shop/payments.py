def pay(total: float, method: str) -> dict:
    if total <= 0:
        raise ValueError("nothing to pay")
    if method not in {"card", "voucher", "paypal"}:
        raise ValueError(f"unsupported payment method: {method}")
    return {"status": "paid", "amount": total, "method": method, "receipt": f"R-{int(total * 100)}"}
