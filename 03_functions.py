"""Level 1: defining functions, defaults, *args, **kwargs, recursion."""


def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


def total(*numbers: float) -> float:
    return sum(numbers)


def describe(**info) -> str:
    return ", ".join(f"{k}={v}" for k, v in info.items())


def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n - 1)


print(greet("Sam"))
print(greet("Sam", greeting="Hi"))
print(total(1, 2, 3, 4.5))
print(describe(lang="Python", level="beginner"))
print(factorial(6))

square = lambda x: x * x
print(list(map(square, range(1, 6))))
