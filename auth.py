"""Register users and check passwords for the Week 9 terminal app."""

from getpass import getpass
from pathlib import Path

import bcrypt

USERS_FILE = Path(__file__).resolve().parent / "DATA" / "users.txt"
LOGIN_FAILED = "Wrong username or password."


def generate_hash(password):
    """Return a salted bcrypt hash as text."""
    password_bytes = password.encode("utf-8")
    return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")


def is_valid_hash(password, hashed):
    """Check a password against a stored hash."""
    try:
        return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
    except ValueError:
        return False


def user_exists(username, path=USERS_FILE):
    """Check whether the username is already registered."""
    path = Path(path)
    try:
        with path.open(encoding="utf-8") as file:
            for line in file:
                stored_name, separator, _ = line.strip().partition(",")
                if separator and stored_name.lower() == username.strip().lower():
                    return True
    except FileNotFoundError:
        return False
    return False


def register_user(username, password, path=USERS_FILE):
    """Validate the registration and append the username and hash."""
    username = username.strip()
    path = Path(path)

    if not username or any(char in username for char in ",\r\n"):
        return False, "Username cannot be empty or contain a comma or line break."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if len(password.encode("utf-8")) > 72:
        return False, "Password must be at most 72 bytes."
    if user_exists(username, path):
        return False, "That username is already taken."

    hashed = generate_hash(password)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(f"{username},{hashed}\n")

    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Check the submitted credentials."""
    username = username.strip().lower()

    try:
        with Path(path).open(encoding="utf-8") as file:
            for line in file:
                stored_name, separator, stored_hash = line.strip().partition(",")
                if separator and stored_name.lower() == username:
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    break
    except FileNotFoundError:
        return False, LOGIN_FAILED

    return False, LOGIN_FAILED


def main():
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ").strip()

        if choice == "3":
            print("Goodbye!")
            break
        if choice not in ("1", "2"):
            print("Choose 1, 2, or 3.")
            continue

        username = input("Username: ")
        password = getpass("Password: ")

        if choice == "1":
            ok, message = register_user(username, password)
        else:
            ok, message = login_user(username, password)

        print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()