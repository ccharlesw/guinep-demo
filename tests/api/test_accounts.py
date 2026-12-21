import pytest

from shop import accounts


@pytest.mark.smoke
def test_sign_in(base_url):
    assert accounts.sign_in("ada@example.com", "correct-horse").startswith("token-")


def test_wrong_password():
    with pytest.raises(PermissionError):
        accounts.sign_in("ada@example.com", "nope")


def test_register_new_user():
    accounts.register("grace@example.com", "longenough")
    assert accounts.sign_in("grace@example.com", "longenough")


@pytest.mark.parametrize("email,password", [("no-at-sign", "longenough"), ("bob@example.com", "short")])
def test_register_rejects_bad_details(email, password):
    with pytest.raises(ValueError):
        accounts.register(email, password)
