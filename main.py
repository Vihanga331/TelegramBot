from telegram_bot.handlers.main_handler import Bothandler
from telegram.ext import ApplicationBuilder

import telegram
import os

TELEGRAM_API_KEY = os.getenv("TELEGRAM_API")

def main():
    try:
        app = ApplicationBuilder().token(TELEGRAM_API_KEY).build()

        bothandler.register(app)
        app.run_polling()
    
    except telegram.error.TimedOut as e:
        print(f"{e} : Reconnecting...")

bothandler = Bothandler()
main()


