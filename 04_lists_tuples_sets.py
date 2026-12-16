"""Level 1: core sequence and set types."""

fruits = ["apple", "banana", "cherry"]
fruits.append("date")
fruits.insert(1, "blueberry")
fruits.remove("banana")
print(fruits, len(fruits), fruits[-1], fruits[1:3])

nums = [5, 2, 9, 1]
print(sorted(nums), sorted(nums, reverse=True), max(nums), min(nums))

point = (3, 4)  # immutable
x, y = point
print("distance from origin:", (x**2 + y**2) ** 0.5)

a, b = {1, 2, 3, 4}, {3, 4, 5}
print("union", a | b, "intersection", a & b, "difference", a - b)

# Remove duplicates while keeping order
dupes = [1, 2, 2, 3, 1, 4]
print(list(dict.fromkeys(dupes)))
