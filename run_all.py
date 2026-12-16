"""Run every example in order and report pass/fail."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent
files = sorted(p for d in ("basic", "intermediate", "advanced") for p in (root / d).glob("[0-9]*.py"))
failed = []
for f in files:
    if f.name.startswith("20_"):  # interactive CLI capstone, run separately
        continue
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True)
    print(("PASS" if r.returncode == 0 else "FAIL"), f.relative_to(root))
    if r.returncode:
        failed.append(f)
        print(r.stderr)
sys.exit(1 if failed else 0)
