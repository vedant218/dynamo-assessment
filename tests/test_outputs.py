from pathlib import Path
import json


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_total_requests():
    """The report's total_requests matches the true request count."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["total_requests"] == 6, "total_requests does not match the true request count"


def test_unique_ips():
    """The report's unique_ips matches the true distinct-IP count."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["unique_ips"] == 3, "unique_ips does not match the true distinct-IP count"


def test_top_path():
    """The report's top_path matches the most frequently requested path."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["top_path"] == "/index.html", "top_path does not match the most frequently requested path"
