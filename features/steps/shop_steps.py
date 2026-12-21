from behave import given, then, when

from shop import accounts
from shop.basket import Basket
from shop.payments import pay


@given('a basket with {qty:d} "{sku}"')
def basket_with(context, qty, sku):
    context.basket = Basket()
    context.basket.add(sku, qty)


@given('the voucher "{code}"')
def voucher(context, code):
    context.basket.apply_voucher(code)


@when('I pay by "{method}"')
def pay_by(context, method):
    context.result = pay(context.basket.total, method)


@then("I see a receipt")
def receipt(context):
    assert context.result["receipt"].startswith("R-")


@then("the total paid is {amount:f}")
def total_paid(context, amount):
    assert context.result["amount"] == amount


@when('I sign in as "{email}" with "{password}"')
def sign_in(context, email, password):
    try:
        context.token, context.error = accounts.sign_in(email, password), None
    except PermissionError as exc:
        context.token, context.error = None, str(exc)


@then("I am signed in")
def signed_in(context):
    assert context.token


@then('I see "{message}"')
def see_message(context, message):
    assert context.error == message
