def greet(name="world"):
    """Print a greeting for the given name."""
    message = f"Hello, {name}!"
    print(message)


if __name__ == "__main__":
    greet("world")
    greet("test")
