from telegram_bot.handlers.main_handler import Bothandler
from telegram.ext import ApplicationBuilder

import telegram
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


# Add error handling Now, and finalize the feature and create a milestone

# fix the output in polls

# Current Works :
# add short term memory to the agent.
# handle errors.
# add ai review button.

