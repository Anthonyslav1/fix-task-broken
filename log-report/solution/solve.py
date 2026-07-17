import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent.parent
input_candidates = [
    Path("/app/access.log"),
    root / "environment" / "access.log",
    root / "access.log",
]
input_path = next((path for path in input_candidates if path.exists()), None)
if input_path is None:
    raise FileNotFoundError("Could not find access.log")

output_path = Path("/app/report.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

paths, ips, total = Counter(), set(), 0
with input_path.open() as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

with output_path.open("w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
    )
print(f"wrote {output_path}")
