import socket
import csv
from pathlib import Path
from datetime import datetime

targets = [
    ("Google DNS", "8.8.8.8", 53),
    ("Cloudflare DNS", "1.1.1.1", 53),
    ("Example HTTPS", "example.com", 443)
]

reports_dir = Path(__file__).resolve().parents[1] / "reports"
reports_dir.mkdir(exist_ok=True)
report_file = reports_dir / "endpoint_health_report.csv"

def check_port(host, port, timeout=3):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "Reachable"
    except Exception as e:
        return f"Unreachable: {type(e).__name__}"

with open(report_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "target_name", "host", "port", "status"])
    for name, host, port in targets:
        writer.writerow([datetime.now().isoformat(timespec="seconds"), name, host, port, check_port(host, port)])

print("Health report created:", report_file)
