USERS = {"ada@example.com": "correct-horse"}


def sign_in(email: str, password: str) -> str:
    if USERS.get(email) != password:
        raise PermissionError("wrong email or password")
    return f"token-for-{email}"


def register(email: str, password: str) -> None:
    if "@" not in email:
        raise ValueError("email looks wrong")
    if len(password) < 8:
        raise ValueError("password must be at least 8 characters")
    if email in USERS:
        raise ValueError("email already registered")
    USERS[email] = password
