import os
import shutil
from datetime import datetime

logs_dir = "/data/data/com.termux/files/home/cybersec-portfolio"
archive_dir = os.path.join(logs_dir, "archive")
if not os.path.exists(archive_dir):
    os.mkdir(archive_dir)

today = datetime.now()
month_year = today.strftime("%Y-%m")

# Files to archive (example)
files_to_archive = [
    "alert_summary.txt",
    "cron_job_log.txt",
    "html_dashboard_log.txt",
    "email_alert_summary_log.txt"
]

for filename in files_to_archive:
    filepath = os.path.join(logs_dir, filename)
    if os.path.isfile(filepath):
        dest = os.path.join(archive_dir, f"{month_year}_{filename}")
        shutil.move(filepath, dest)
        print(f"Archived {filename} to {dest}")
    else:
        print(f"{filename} not found, skipping.")
