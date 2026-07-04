from pathlib import Path
import json
import os

def get_report_path():
    # Works both locally and in Docker/Harbor
    return Path(os.getenv("REPORT_PATH", "app/report.json"))

def test_report_exists():
    """Checks report.json exists"""
    assert get_report_path().exists()

def test_valid_json():
    """Checks JSON validity"""
    data = json.loads(get_report_path().read_text())
    assert isinstance(data, dict)

def test_required_fields():
    """Checks required keys"""
    data = json.loads(get_report_path().read_text())
    for k in ["total_requests", "unique_ips", "top_endpoint"]:
        assert k in data