from telegram_bot.handlers.main_handler import Bothandler
from telegram.ext import ApplicationBuilder

import telegram
import time
import os

TELEGRAM_API_KEY = os.getenv("TELEGRAM_API")

bothandler = Bothandler()

app = ApplicationBuilder().token(TELEGRAM_API_KEY).build()
bothandler.register(app)

def main() -> None:   
    app.run_polling()
    

while True:
    try:
        main()
    except telegram.error.TimedOut as e:
        print(f"{e} : Reconnecting...")
        app.stop_running() 
        time.sleep(5)
        continue
