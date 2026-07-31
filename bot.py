import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Environment variable से Token लें (Render पर सेट करेंगे)
TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')
IMAGE_URL = "https://cosplaytele.com/wp-content/uploads/2023/11/Umeko-J-cosplay-Yor-Forger-Originall-Outfit-Spy-x-Family-67_result.webp"
BUTTON_URL = "http://t.me/zxhubstream_bot/app"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Visit Website", url=BUTTON_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    user_name = update.effective_user.first_name
    caption = f"Welcome, {user_name}! 👋\n\nClick the button below:"
    await update.message.reply_photo(photo=IMAGE_URL, caption=caption, reply_markup=reply_markup)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    print("Bot is running...")
    app.run_polling()