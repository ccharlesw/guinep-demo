import os

import pytest

from shop import accounts


@pytest.fixture
def base_url() -> str:
    # The tests use the in-repo pretend shop; BASE_URL only shows which
    # environment guinep picked, as a real suite would.
    return os.environ.get("BASE_URL", "http://localhost:8000")


@pytest.fixture(autouse=True)
def fresh_users():
    saved = dict(accounts.USERS)
    yield
    accounts.USERS.clear()
    accounts.USERS.update(saved)
