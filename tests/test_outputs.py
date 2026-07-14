import json


def load_report():
    with open("/app/report.json") as f:
        return json.load(f)


def test_total_requests():
    """Success Criterion 1: report contains the correct total request count."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 2: report contains the correct unique IP count."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 3: report contains the correct most requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"