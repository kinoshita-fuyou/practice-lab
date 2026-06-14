from practice_lab.main import greet


def test_greet_returns_expected_message() -> None:
    assert greet("Python") == "Hello, Python!"
