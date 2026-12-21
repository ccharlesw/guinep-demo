import pytest

from shop import catalogue


@pytest.mark.smoke
def test_product_has_price(base_url):
    assert catalogue.find("tea")["price"] == 3.50


def test_unknown_product_is_an_error():
    with pytest.raises(KeyError):
        catalogue.find("spoon")


@pytest.mark.parametrize("sku,expected", [("tea", True), ("mug", True), ("cake", False)])
def test_stock(sku, expected):
    assert catalogue.in_stock(sku) is expected
