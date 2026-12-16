"""Level 2: closures and decorators."""
import functools
import time


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper


def retry(times=3):
    """Decorator factory: decorator that takes arguments."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    print(f"attempt {attempt} failed: {exc}")
            raise RuntimeError(f"{func.__name__} failed after {times} tries")
        return wrapper
    return decorator


@timer
def slow_sum(n):
    return sum(range(n))


calls = {"n": 0}


@retry(times=3)
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("network down")
    return "success"


if __name__ == "__main__":
    c = make_counter()
    print(c(), c(), c())
    print(slow_sum(2_000_000))
    print(flaky())
