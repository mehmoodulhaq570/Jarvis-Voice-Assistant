"""Voice-only Jarvis."""
from .commands import handle
from .speech import take_command, wish_me


def run(extras=None):
    wish_me()
    while True:
        query = take_command().lower()
        handle(query, extras)


if __name__ == "__main__":
    run()
