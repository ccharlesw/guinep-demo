from shop import accounts

SAVED = dict(accounts.USERS)


def before_scenario(context, scenario):
    accounts.USERS.clear()
    accounts.USERS.update(SAVED)
