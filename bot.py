import os
import random
import string

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

KEYBOARD = InlineKeyboardMarkup([[
    InlineKeyboardButton("ثلاثي", callback_data="3"),
    InlineKeyboardButton("رباعي", callback_data="4"),
    InlineKeyboardButton("خماسي", callback_data="5"),
]])


def generate_username(length):
    chars = string.ascii_lowercase + string.digits + "_."
    while True:
        name = "".join(random.choices(chars, k=length))
        # تيك توك ما يقبل يوزر ينتهي بنقطة
        if not name.endswith("."):
            return name


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اختر نوع اليوزر:", reply_markup=KEYBOARD)


async def send_usernames(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    length = int(query.data)
    names = "\n".join("@" + generate_username(length) for _ in range(30))
    await query.message.reply_text(names, reply_markup=KEYBOARD)


def main():
    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(send_usernames))
    app.run_polling()


if __name__ == "__main__":
    main()
