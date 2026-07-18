import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_valid_json_exact_keys():
    """Criterion 1: /app/report.json exists, is valid JSON, and contains
    exactly the keys total_requests, unique_ips, and top_path."""
    assert REPORT.exists(), "no report.json found"
    data = _load()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests is an integer equal to the number of
    non-empty lines in /app/access.log (6)."""
    value = _load()["total_requests"]
    assert isinstance(value, int)
    assert value == 6


def test_unique_ips():
    """Criterion 3: unique_ips is an integer equal to the number of distinct
    client IP addresses in the log (3)."""
    value = _load()["unique_ips"]
    assert isinstance(value, int)
    assert value == 3


def test_top_path():
    """Criterion 4: top_path is the request path that appears most frequently
    in the log's request lines (/index.html)."""
    assert _load()["top_path"] == "/index.html"