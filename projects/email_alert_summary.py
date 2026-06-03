import yagmail
import datetime
import os

receiver_emails = ["zacariah.cybersec@gmail.com", "t.nyandoro@yahoo.com"]
subject = f"📊 Daily Alert Summary - {datetime.datetime.now().strftime('%Y-%m-%d')}"
summary_file = "/data/data/com.termux/files/home/cybersec-portfolio/alert_summary.txt"
log_file = "/data/data/com.termux/files/home/cybersec-portfolio/cron_job_log.txt"

try:
    with open(summary_file, "r") as f:
        body = f.read()
except FileNotFoundError:
    body = "Alert summary file not found."

attachments = []
if os.path.isfile(log_file):
    attachments.append(log_file)

yag = yagmail.SMTP("zacariah.cybersec@gmail.com", "nyutvmjeysraitov")  # Your app password

yag.send(
    to=receiver_emails,
    subject=subject,
    contents=body,
    attachments=attachments
)

print(f"Alert summary email sent to: {', '.join(receiver_emails)} with attachments: {attachments}")
