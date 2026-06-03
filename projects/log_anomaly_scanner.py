import os
from datetime import datetime

log_file = "/data/data/com.termux/files/home/cybersec-portfolio/projects/threat_tracker/logs/threat_report_20250805_232634.txt"
keywords = ["ERROR", "CRITICAL", "FAILED", "WARNING", "UNAUTHORIZED"]

alerts_found = []

if os.path.isfile(log_file):
    with open(log_file, "r") as f:
        for line in f:
            for kw in keywords:
                if kw in line:
                    alerts_found.append(line.strip())
else:
    print(f"Log file {log_file} not found.")

if alerts_found:
    print(f"Anomalies detected ({len(alerts_found)} occurrences):")
    for alert in alerts_found:
        print(alert)
else:
    print("No anomalies detected.")
