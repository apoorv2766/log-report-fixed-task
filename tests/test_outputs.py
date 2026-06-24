import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def test_success_criterion_1_report_exists():
    """Success criterion 1: output exists at exactly /app/report.json."""
    assert REPORT_PATH.exists(), "missing /app/report.json"


def test_success_criterion_2_json_schema():
    """Success criterion 2: JSON is valid and has exactly the required keys/types."""
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_success_criterion_3_expected_values():
    """Success criterion 3: values match the provided access.log exactly."""
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    assert data == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }
