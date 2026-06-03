import yagmail
import os
from datetime import datetime

# Email setup 
yag = yagmail.SMTP("zacariah.cybersec@gmail.com", "nyutvmjeysraitov")

# Paths
home = "/data/data/com.termux/files/home"
log_folder = f"{home}/cybersec-portfolio"
log_file = f"{log_folder}/upload_log_rclone.txt"
activity_file = f"{log_folder}/upload_log_activity.txt"

# Email content
subject = f"🚨 Daily Security Logs - {datetime.now().strftime('%Y-%m-%d')}"
body = f"""
Hello Analyst Zacariah,

✅ The system has completed its scheduled daily task at {datetime.now().strftime('%H:%M:%S')}.
✅ The system has completed its scheduled daily task at {datetime.datetime.now().strftime('%H:%M:%S')}.

📁 Included Logs:
- upload_log_rclone.txt → Cloud sync report (via Rclone)
- upload_log_activity.txt → Security threat tracker output

Please review these files for any unusual patterns.

Regards,  
📡 CyberSec-Termux Bot
"""
# Attach logs
attachments = [log_file, activity_file]

# Send email
yag.send(
    to="zacariah.cybersec@gmail.com",
    subject=subject,
    contents=body,
    attachments=attachments
)
