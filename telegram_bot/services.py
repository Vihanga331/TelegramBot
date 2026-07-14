import os
import telegram

from telegram import Update
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
                ApplicationBuilder,
                CommandHandler,
                ContextTypes,
                MessageHandler,
                filters
            )

from agent.chatbot import Agent
from telegram_bot.handlers.main_handler import Services



class CreateAccount:
    def __init__(self):
        pass


    def menu_bar(self):
        pass

    def _get_user_credintials(self):
        pass

