def hello() -> str:
    return "Hello from modern-python-2024-demo!"


def main() -> None:
    """Console-script entry point: print instead of returning a string.

    A return value is treated as a process exit code, so `return hello()`
    made the generated script exit 1 with the message on stderr.
    """
    print(hello())
