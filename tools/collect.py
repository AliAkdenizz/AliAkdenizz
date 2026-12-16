"""Count commits per day in local project repos and save them to tools/commits.json.

Usage: python tools/collect.py <repo path> [<repo path> ...]
Only dates and totals are saved: no messages, file names or paths.
"""
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)
days = Counter()
for repo in sys.argv[1:]:
    out = subprocess.run(["git", "-C", repo, "log", "--format=%as"], capture_output=True, text=True, check=True)
    days.update(out.stdout.split())
target = Path(__file__).parent / "commits.json"
target.write_text(json.dumps(dict(sorted(days.items())), indent=0) + "\n", encoding="utf-8", newline="\n")
print(f"{sum(days.values())} commits on {len(days)} days")
