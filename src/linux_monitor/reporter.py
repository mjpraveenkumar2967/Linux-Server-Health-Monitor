import json
from datetime import datetime, timezone
from pathlib import Path

from .monitor import get_health_report


def generate_alerts(report):
    alerts = []

    if report["cpu_usage"] >= 80:
        alerts.append("WARNING: High CPU utilization")

    if report["memory"]["percent"] >= 80:
        alerts.append("WARNING: High memory utilization")

    if report["disk"]["percent"] >= 80:
        alerts.append("WARNING: High disk utilization")

    if not alerts:
        alerts.append("OK: All monitored resources are within limits")

    return alerts


def generate_report(output_dir="reports"):
    report = get_health_report()

    report["alerts"] = generate_alerts(report)
    report["generated_at"] = datetime.now(timezone.utc).isoformat()

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    filename = (
        "health_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".json"
    )

    file_path = output_path / filename

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return file_path
