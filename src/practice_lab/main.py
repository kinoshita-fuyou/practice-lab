"""Simple CLI entry point for practice."""


def greet(name: str = "world") -> str:
    return f"Hello, {name}!"


def main() -> None:
    message = greet()
    print(message)


if __name__ == "__main__":
    main()
