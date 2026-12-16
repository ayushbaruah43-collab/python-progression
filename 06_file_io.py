"""Level 1: reading and writing files safely."""
import os
import tempfile

path = os.path.join(tempfile.gettempdir(), "demo_notes.txt")

with open(path, "w", encoding="utf-8") as f:
    f.write("line one\n")
    f.writelines(["line two\n", "line three\n"])

with open(path, "a", encoding="utf-8") as f:
    f.write("line four\n")

with open(path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip())

print("exists:", os.path.exists(path), "size:", os.path.getsize(path), "bytes")
os.remove(path)
