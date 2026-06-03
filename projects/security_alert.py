#!/usr/bin/env python3
import yagmail
from datetime import datetime

# Email credentials
sender_email = "zacariah.cybersec@gmail.com"
sender_password = "nyutvmjeysraitov"  # App password

# Recipients list
recipients = [
    "zacariah.cybersec@gmail.com",  # Primary - fast delivery
    "t.nyandoro@yahoo.com"          # Backup - archive
]

# Create Yagmail client
yag = yagmail.SMTP(sender_email, sender_password)

# Test or alert message
subject = f"🚨 Security Alert - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
contents = "This is a test alert from Termux. If you receive this in both Gmail and Yahoo, it's working."

# Send to both addressesimport os

log_dir = "/data/data/com.termux/files/home/cybersec-portfolio/projects/threat_tracker/logs"
attachments = [
    os.path.join(log_dir, "daily_cron_log.txt"),
    os.path.join(log_dir, "threat_report_20250805_232634.txt"),
    os.path.join(log_dir, "vpn_identity_log.txt")
]

# Filter only files that actually exist
attachments = [f for f in attachments if os.path.isfile(f)]
yag.send(to=recipients, subject=subject, contents=contents)

# Log the alert after sending
import datetime
with open("/data/data/com.termux/files/home/cybersec-portfolio/alert_log.txt", "a") as log:
    log.write(f"{datetime.datetime.now()} - Alert sent to: zacariah.cybersec@gmail.com, t.nyandoro@yahoo.com\n")

print(f"[+] Alert sent to: {', '.join(recipients)}")
