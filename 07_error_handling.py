"""Level 1: try/except/else/finally and raising errors."""


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    except TypeError as exc:
        print("Bad types:", exc)
        return None
    else:
        return result
    finally:
        print("division attempted")


print(safe_divide(10, 2))
print(safe_divide(1, 0))
print(safe_divide("a", 2))


def set_age(age: int) -> int:
    if age < 0:
        raise ValueError("age cannot be negative")
    return age


try:
    set_age(-5)
except ValueError as exc:
    print("Caught:", exc)
