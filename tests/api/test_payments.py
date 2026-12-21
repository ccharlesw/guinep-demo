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
