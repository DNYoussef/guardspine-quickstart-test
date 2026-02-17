"""Simple web app for testing GuardSpine CodeGuard."""


def greet(name: str) -> str:
    """Return a greeting message."""
    if not name:
        return "Hello, World!"
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Subtract b from a."""
    return a - b


def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


if __name__ == "__main__":
    print(greet("GuardSpine"))

