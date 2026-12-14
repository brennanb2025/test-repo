import sys


def greet(name="world"):
    """Print a greeting for the given name."""
    message = f"Hello, {name}!"
    print(message)


if __name__ == "__main__":
    names = sys.argv[1:] or ["world", "test"]
    for name in names:
        greet(name)
