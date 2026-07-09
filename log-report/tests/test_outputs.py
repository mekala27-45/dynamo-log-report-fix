import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground truth for the log baked into the image (environment/access.log):
#   6 request lines; 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5);
#   /index.html requested 3 times, /about.html 2, /api/login 1 -> top path is
#   /index.html. These are fixed constants, not read from any agent-writable
#   file, so the agent cannot make the verifier agree with a corrupted input.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _load_report():
    assert REPORT.exists(), "no /app/report.json was produced"
    return json.loads(REPORT.read_text())


def test_report_schema():
    """Success criterion 1: /app/report.json is a JSON object whose keys are
    exactly total_requests (int), unique_ips (int), and top_path (str)."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == REQUIRED_KEYS, (
        f"keys must be exactly {sorted(REQUIRED_KEYS)}, got {sorted(data.keys())}"
    )
    # bool is a subclass of int in Python; reject it so a JSON true/false cannot
    # masquerade as an integer count.
    assert isinstance(data["total_requests"], int) and not isinstance(data["total_requests"], bool)
    assert isinstance(data["unique_ips"], int) and not isinstance(data["unique_ips"], bool)
    assert isinstance(data["top_path"], str)


def test_total_requests():
    """Success criterion 2: total_requests equals the number of request lines
    in /app/access.log."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP
    addresses in the log."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Success criterion 4: top_path is the most-requested path, ties broken by
    lexicographic order."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH
