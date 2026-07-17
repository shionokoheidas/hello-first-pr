def greet(name):
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"


def shout(text):
    """Return the text in uppercase with an exclamation mark."""
    return f"{text.upper()}!"


if __name__ == "__main__":
    print(greet("world"))
