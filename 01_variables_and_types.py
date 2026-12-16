"""Level 1: variables, basic types, and string formatting."""

name = "Ada"
age = 36
height_m = 1.68
is_programmer = True

print(f"{name} is {age} years old and {height_m} m tall.")
print("Types:", type(name).__name__, type(age).__name__, type(height_m).__name__, type(is_programmer).__name__)

# Arithmetic
a, b = 17, 5
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)

# Type conversion
print(int("42") + 1, str(3.14) + "!", float("2.5") * 2)

if __name__ == "__main__":
    pass
