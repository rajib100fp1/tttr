from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

async def handle_numbers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    lines = update.message.text.strip().splitlines()
    numbers = [line.strip() for line in lines if line.strip().isdigit()]

    if not numbers:
        await update.message.reply_text("No valid phone numbers found.")
        return

    for number in numbers:
        await update.message.reply_text(number)

if __name__ == '__main__':
    from os import getenv

    app = ApplicationBuilder().token(getenv("BOT_TOKEN")).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_numbers))
    app.run_polling()
