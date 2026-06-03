import datetime
import asyncio
import re
from collections import Counter
from telegram import Bot
from telegram.ext import Application

# ---------- CONFIG ----------
BOT_TOKEN = "8496991008:AAG259N1NtTZIB8V8q8d8nejEybJfpNRK6U"
CHAT_ID = 5854448634  # Your personal Telegram ID
LOG_FILE = "/data/data/com.termux/files/home/cybersec-portfolio/projects/logs/auth.log"  # Path to your log file
FAILED_LOGIN_THRESHOLD = 3
IP_THRESHOLD = 3  # Number of attempts from same IP to trigger alert
USERNAME_THRESHOLD = 2  # Number of failed attempts by same username
# -----------------------------

async def send_telegram_alert(message: str):
    """Send message to Telegram via bot."""
    app = Application.builder().token(BOT_TOKEN).build()
    await app.bot.send_message(chat_id=CHAT_ID, text=message)
    await app.shutdown()

def analyze_logs():
    """Analyze logs for failed logins, suspicious IPs, and unusual usernames."""
    try:
        with open(LOG_FILE, "r") as f:
            logs = f.readlines()
    except FileNotFoundError:
        return "⚠️ Log file not found!"
def save_to_summary(alert_message):
    """Append alerts to the daily summary log."""
    today = datetime.date.today()
    summary_file = f"logs/summary_{today}.log"
    with open(summary_file, "a") as f:
        f.write(alert_message + "\n")
    alert_messages = []

    # --- Detect failed logins ---
    failed_lines = [line for line in logs if "Failed password" in line]
    if len(failed_lines) > FAILED_LOGIN_THRESHOLD:
        alert_messages.append(f"⚠️ {len(failed_lines)} failed login attempts detected!")

    # --- Detect suspicious IPs ---
    ip_list = [re.search(r"from (\d+\.\d+\.\d+\.\d+)", line).group(1)
               for line in failed_lines if re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)]
    ip_counter = Counter(ip_list)
    for ip, count in ip_counter.items():
        if count > IP_THRESHOLD:
            alert_messages.append(f"⚠️ Suspicious IP: {ip} with {count} failed attempts")

    # --- Detect unusual usernames ---
    usernames = [re.search(r"for (\w+)", line).group(1)
                 for line in failed_lines if re.search(r"for (\w+)", line)]
    username_counter = Counter(usernames)
    unusual_users = [user for user, count in username_counter.items() if count > USERNAME_THRESHOLD]
    if unusual_users:
        alert_messages.append(f"⚠️ Unusual usernames: {', '.join(unusual_users)}")

    if alert_messages:
        if alert_messages:
    result = "\n".join(alert_messages)
    save_to_summary(result)  # save to daily summary
    return result
else:
    result = "✅ MyCyberSecBot: No suspicious activity detected."
    save_to_summary(result)  # save even if no activity
    return result
async def main():
    message = analyze_logs()
    await send_telegram_alert(message)

if __name__ == "__main__":
    asyncio.run(main())
