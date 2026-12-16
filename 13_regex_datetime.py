"""Level 2: regular expressions, datetime, collections."""
import re
from collections import Counter, defaultdict, namedtuple, deque
from datetime import datetime, timedelta

log = """2024-03-01 12:00:01 ERROR disk full
2024-03-01 12:05:10 INFO backup started
2024-03-02 08:30:00 ERROR timeout
2024-03-02 09:00:00 WARN slow query"""

pattern = re.compile(r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>[\d:]+) (?P<level>[A-Z]+) (?P<msg>.+)")
entries = [m.groupdict() for m in map(pattern.match, log.splitlines()) if m]

print(Counter(e["level"] for e in entries))
by_date = defaultdict(list)
for e in entries:
    by_date[e["date"]].append(e["msg"])
print(dict(by_date))

emails = re.findall(r"[\w.]+@[\w.]+\.\w+", "Contact a.b@x.com or sales@shop.io today")
print(emails)

start = datetime.strptime("2024-03-01 12:00", "%Y-%m-%d %H:%M")
print((start + timedelta(days=45)).strftime("%A, %d %B %Y"))

Point = namedtuple("Point", "x y")
print(Point(1, 2))
recent = deque(maxlen=3)
for i in range(6):
    recent.append(i)
print(recent)
