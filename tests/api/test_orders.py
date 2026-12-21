import pytest

from shop.basket import Basket
from shop.payments import pay


@pytest.mark.smoke
def test_place_order(base_url):
    basket = Basket()
    basket.add("tea", 2)
    basket.add("mug")
    assert pay(basket.total, "card")["status"] == "paid"


@pytest.mark.smoke
def test_voucher_discount():
    basket = Basket()
    basket.add("mug", 2)
    basket.apply_voucher("WELCOME10")
    assert basket.total == 14.40


def test_out_of_stock_cannot_be_added():
    with pytest.raises(ValueError, match="out of stock"):
        Basket().add("cake")


def test_remove_line():
    basket = Basket()
    basket.add("tea")
    basket.remove("tea")
    assert basket.count == 0


@pytest.mark.slow
def test_large_order():
    basket = Basket()
    for _ in range(500):
        basket.add("tea")
    assert basket.total == 1750.00
