#!/usr/bin/env python3

import os
import datetime
import yagmail

# --- Configuration ---
SENDER_EMAIL = "zacariah.cybersec@gmail.com"
RECEIVER_EMAIL = "zacariah.cybersec@gmail.com"  # you can add more emails separated by commas
APP_PASSWORD = "hyabeoujkkndnnjk"  # your 16-character Gmail App Password
LOGS_DIR = "/data/data/com.termux/files/home/cybersec-portfolio/projects/logs"

# --- Determine today's summary log ---
today = datetime.date.today()
summary_file = os.path.join(LOGS_DIR, f"summary_{today}.log")

# --- Read summary content safely ---
if os.path.exists(summary_file):
    with open(summary_file, "r") as f:
        summary_content = f.read()
else:
    summary_content = "⚠️ No summary log found for today."

# --- Send email ---
subject = f"Daily Security Summary - {today}"

try:
    yag = yagmail.SMTP(SENDER_EMAIL, APP_PASSWORD)
    yag.send(to=RECEIVER_EMAIL, subject=subject, contents=summary_content)
    print("✅ Email summary sent successfully")
except Exception as e:
    print(f"❌ Failed to send email: {e}")
