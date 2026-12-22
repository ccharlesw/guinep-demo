import pytest

from shop.payments import pay


@pytest.mark.parametrize("method", ["card", "voucher", "paypal"])
def test_supported_methods(method):
    assert pay(10.0, method)["method"] == method


def test_receipt_number():
    assert pay(12.34, "card")["receipt"] == "R-1234"


def test_zero_total_is_refused():
    with pytest.raises(ValueError):
        pay(0, "card")


def test_gift_card_covers_small_order():
    from shop import payments

    payments.GIFT_CARDS["GC-1"] = 20.00
    assert payments.pay_with_gift_card(5.00, "GC-1") == {"status": "paid", "gift_card": 5.00, "card": 0}


def test_gift_card_then_card():
    from shop import payments

    payments.GIFT_CARDS["GC-2"] = 20.00
    assert payments.pay_with_gift_card(30.00, "GC-2")["card"] == 10.00
