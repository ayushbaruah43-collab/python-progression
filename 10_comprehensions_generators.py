"""Level 2: comprehensions, generators, itertools."""
import itertools

squares = [x * x for x in range(10) if x % 2 == 0]
lookup = {w: len(w) for w in ["python", "is", "fun"]}
unique_lengths = {len(w) for w in ["a", "bb", "cc", "ddd"]}
print(squares, lookup, unique_lengths)

matrix = [[1, 2, 3], [4, 5, 6]]
print([n for row in matrix for n in row], [list(col) for col in zip(*matrix)])


def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print(list(itertools.islice(fibonacci(), 12)))

# Generator expressions are lazy: no giant list in memory
print(sum(n * n for n in range(1_000_000)))

print(list(itertools.combinations("ABC", 2)))
print(list(itertools.permutations([1, 2, 3], 2))[:4])
for key, group in itertools.groupby("aaabbc"):
    print(key, len(list(group)))
