"""Level 1: dictionaries and string methods."""

text = "the quick brown fox jumps over the lazy dog the end"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
print("most common:", max(counts, key=counts.get))

person = {"name": "Linus", "age": 55}
person["city"] = "Portland"
for key, value in person.items():
    print(key, "=", value)

s = "  Hello, World  "
print(s.strip().lower(), s.upper(), s.replace("World", "Python"))
print("-".join(["a", "b", "c"]), "python"[::-1], "abc" in "xabcx")
print("racecar" == "racecar"[::-1])
