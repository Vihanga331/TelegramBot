from telegram_bot.handlers.main_handler import Bothandler

from telegram import Update
from telegram.ext import (
                ApplicationBuilder,
                CallbackQueryHandler,
                CommandHandler,
                ContextTypes,
                MessageHandler,
                filters
            )

import telegram
import time as t
import os

TELEGRAM_API_KEY = os.getenv("TELEGRAM_API")

def main():
    try:
        app = ApplicationBuilder().token(TELEGRAM_API_KEY).build()

        # All handler are called in here
        bothandler.register(app)
        app.run_polling()
    
    except telegram.error.TimedOut as e:
        print(f"{e} : Reconnecting...")

bothandler = Bothandler()
main()



# Learn Pydantic and typings.