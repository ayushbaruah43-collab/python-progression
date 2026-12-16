"""Level 2: standard-library data handling: json, csv, pathlib."""
import csv
import json
import tempfile
from pathlib import Path

workdir = Path(tempfile.mkdtemp())

data = [
    {"name": "Ana", "dept": "Eng", "salary": 120},
    {"name": "Bo", "dept": "Eng", "salary": 100},
    {"name": "Cy", "dept": "Ops", "salary": 80},
]

json_file = workdir / "staff.json"
json_file.write_text(json.dumps(data, indent=2))
loaded = json.loads(json_file.read_text())

csv_file = workdir / "staff.csv"
with csv_file.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(loaded)

totals: dict[str, int] = {}
with csv_file.open() as f:
    for row in csv.DictReader(f):
        totals[row["dept"]] = totals.get(row["dept"], 0) + int(row["salary"])

print("payroll by dept:", totals)
print("files:", sorted(p.name for p in workdir.glob("*")))
