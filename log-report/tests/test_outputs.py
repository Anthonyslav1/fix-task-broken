import json
from pathlib import Path
import pytest


@pytest.fixture
def report_data():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    with open(report_path) as f:
        return json.load(f)


def test_report_is_json_object(report_data):
    """Verifies Criterion 1: Write a JSON object to /app/report.json."""
    assert isinstance(report_data, dict), "report.json must contain a JSON object"


def test_report_has_exact_keys(report_data):
    """Verifies Criterion 2: The JSON object must contain exactly these keys: total_requests, unique_ips, and top_path."""
    assert set(report_data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests(report_data):
    """Verifies Criterion 3: total_requests must equal the number of log lines in the access log."""
    assert report_data.get("total_requests") == 6, f"Expected 6 total_requests, got {report_data.get('total_requests')}"


def test_unique_ips(report_data):
    """Verifies Criterion 4: unique_ips must equal the number of distinct client IP addresses in the log."""
    assert report_data.get("unique_ips") == 3, f"Expected 3 unique_ips, got {report_data.get('unique_ips')}"


def test_top_path(report_data):
    """Verifies Criterion 5: top_path must equal the single most frequently requested path."""
    assert report_data.get("top_path") == "/index.html", f"Expected /index.html top_path, got {report_data.get('top_path')}"
