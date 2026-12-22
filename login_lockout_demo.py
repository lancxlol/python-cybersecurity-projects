"""Toy login lockout demonstration using in-memory example credentials.

This is not suitable for real authentication: it has no database, hashing,
persistent lockout, rate limiting or secure account management.
"""
from getpass import getpass

MAX_ATTEMPTS = 5
DEMO_USERNAME = "demo"
DEMO_PASSWORD = "ExampleOnly-ChangeMe"

def login(username: str, password: str, attempts: dict[str, int]) -> bool:
    if attempts.get(username, 0) >= MAX_ATTEMPTS:
        print("Demo account is locked until the program restarts.")
        return False

    if username == DEMO_USERNAME and password == DEMO_PASSWORD:
        attempts[username] = 0
        print("Demo login successful.")
        return True

    attempts[username] = attempts.get(username, 0) + 1
    remaining = MAX_ATTEMPTS - attempts[username]
    print(f"Login failed. Attempts remaining: {remaining}")
    if remaining == 0:
        print("Demo account locked.")
    return False

def main() -> None:
    attempts: dict[str, int] = {}
    print("Demo credentials: username 'demo'; password 'ExampleOnly-ChangeMe'")
    while True:
        username = input("Username (or 'quit'): ").strip()
        if username.casefold() == "quit":
            break
        login(username, getpass("Password: "), attempts)

if __name__ == "__main__":
    main()
