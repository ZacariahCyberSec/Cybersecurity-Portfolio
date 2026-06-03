import requests

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHAT_ID = "YOUR_TELEGRAM_CHAT_ID"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    response = requests.post(url, data=payload)
    if response.status_code == 200:
        print("Telegram message sent.")
    else:
        print(f"Failed to send message. Status: {response.status_code}, Response: {response.text}")

if __name__ == "__main__":
    send_telegram_message("🚨 *Daily Security Alert* 🚨\nYour alert summary is ready. Check your email or dashboard.")
