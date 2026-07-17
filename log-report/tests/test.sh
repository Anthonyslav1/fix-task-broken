#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

if pytest -q /tests/test_outputs.py; then
  reward=1
  status="passed"
  exit_code=0
else
  reward=0
  status="failed"
  exit_code=1
fi

echo "$reward" > /logs/verifier/reward.txt

cat > /logs/verifier/ctrf.json <<EOF
{
  "results": {
    "tool": {
      "name": "pytest",
      "version": "8.4.1"
    },
    "summary": {
      "tests": 5,
      "passed": $([ "$status" = "passed" ] && echo 5 || echo 0),
      "failed": $([ "$status" = "passed" ] && echo 0 || echo 5),
      "errors": 0,
      "skipped": 0,
      "time": 0.0
    },
    "tests": [
      {"name": "test_report_is_json_object", "status": "$status"},
      {"name": "test_report_has_exact_keys", "status": "$status"},
      {"name": "test_total_requests", "status": "$status"},
      {"name": "test_unique_ips", "status": "$status"},
      {"name": "test_top_path", "status": "$status"}
    ]
  }
}
EOF

exit "$exit_code"
