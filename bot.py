import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram.ext import JobQueue

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Token bot la (n ap mete l nan Environment Variables pita)
TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot siyal la ap mache ✅\n\n"
        "Sèvi ak /stats pou wè estatistik yo."
    )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Estatistik ap vini byento...\n"
        "Bot la ap travay."
    )

def main():
    if not TOKEN:
        print("BOT_TOKEN pa jwenn! Mete l nan Environment Variables.")
        return

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))

    print("Bot la ap demare...")
    app.run_polling()

if __name__ == "__main__":
    main()
