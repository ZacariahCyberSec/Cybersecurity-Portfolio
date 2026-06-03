from telegram import Bot

# Your bot token from BotFather
BOT_TOKEN = "8496991008:AAG259N1NtTZIB8V8q8d8nejEybJfpNRK6U"

# Replace with your Telegram user ID or a channel ID
CHAT_ID = "YOUR_CHAT_ID_HERE"

bot = Bot(token=BOT_TOKEN)
bot.send_message(chat_id=CHAT_ID, text="✅ MyCyberSecBot is online and ready!")
