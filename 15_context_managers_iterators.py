"""Level 3: custom context managers and the iterator protocol."""
import time
from contextlib import contextmanager, suppress


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False  # do not swallow exceptions


@contextmanager
def temporary_value(container: dict, key, value):
    sentinel = object()
    old = container.get(key, sentinel)
    container[key] = value
    try:
        yield container
    finally:
        if old is sentinel:
            del container[key]
        else:
            container[key] = old


class Countdown:
    """Iterable AND iterator."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


if __name__ == "__main__":
    with Timer() as t:
        sum(range(1_000_000))
    print(f"elapsed: {t.elapsed:.4f}s")

    config = {"debug": False}
    with temporary_value(config, "debug", True):
        print("inside:", config)
    print("after:", config)

    print(list(Countdown(5)))
    with suppress(FileNotFoundError):
        open("/nonexistent/file")
