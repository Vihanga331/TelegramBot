from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram import Update
from telegram.ext import (
    CallbackQueryHandler,
    PollAnswerHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters
)

from agent.chatbot import Agent
from .poll import PollHandler
from telegramify_markdown import markdownify
from telegram.constants import ParseMode

# Handling user states.
class UserState:
    CHAT = "chat"
    SETTINGS_ADD_API_KEY = "settings:add_api_key"
    SETTINGS_CREATE_ACCOUNT = "settings:create_account"

    @staticmethod
    def get(context: ContextTypes.DEFAULT_TYPE):
        return context.user_data.get("state", UserState.CHAT)
    
    @staticmethod
    def set(context: ContextTypes.DEFAULT_TYPE, state: str):
        context.user_data["state"]  = state

    @staticmethod
    def clear(context: ContextTypes.DEFAULT_TYPE):
        context.user_data["state"] = UserState.CHAT


# Handle the Normal Text for the bot
class TextRouter:
    def __init__(self, chat_handler: ChatHandler, settings_handler: SettingsHandler):
        self.chat_handler = chat_handler
        self.settings_handler = settings_handler

    async def handle(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        state = UserState.get(context) 

        if state.startswith("settings"):
            await self.settings_handler.handle_text(update, context)
        else:
            await self.chat_handler.handle_text(update, context) # add  check 'chat' to this.


# Handle the stream later.
class ChatHandler:
    def __init__(self, poll):
        self.agent = Agent(poll)

    async def handle_text(self, update: Update, context:ContextTypes.DEFAULT_TYPE):
        text = update.message.text

        msg = await update.effective_message.reply_text("Generating content wait few Sec...")
        response = await self.agent.chat(
            message=text,
            update=update,
            context=context,
            )

        # await msg.delete()
        message = markdownify(response)
        await msg.edit_text(
            text=message, 
            parse_mode=ParseMode.MARKDOWN_V2
            )
            

# Settings command handler
class SettingsHandler:
    async def settings(self, update: Update):
        keyboard = [
            [
                InlineKeyboardButton(
                    "Account Details",
                    callback_data="settings:account_details",
                ),
                InlineKeyboardButton(
                    "➕ Add API Key",
                    callback_data="settings:add_api_key",
                ),
            ],
            [
                InlineKeyboardButton(
                    "Create Account",
                    callback_data="settings:create_account",
                )
            ],
            [
                InlineKeyboardButton(
                    "❌ Cancel",
                    callback_data="settings:cancel",
                )
            ],
        ]

        await update.message.reply_text(
            "Change User Settings",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    async def handle_buttons(self, update: Update ,context: ContextTypes):

        query = update.callback_query
        await query.answer()

        action = query.data.split(":")[1]

        if action == "add_api_key":
            UserState.set(context, UserState.SETTINGS_ADD_API_KEY)
            await query.edit_message_text("Send your API key")

        elif action == "create_account":
            UserState.set(context, UserState.SETTINGS_CREATE_ACCOUNT)

            msg = (
                "✅ Enter your User Data in This Format to Create an account\n\n"
                "1️⃣ username : <username>\n"
                "2️⃣ key      : <your api key>\n"
                "3️⃣ key_type : <gemini/openai/openrouter>"
            )

            await query.edit_message_text(msg)

        elif action == "account_details":
            await query.edit_message_text("Account details feature coming soon.")

        elif action == "cancel":
            UserState.clear(context)
            await query.edit_message_text("Settings cancelled")

    # You call this function in TextHandler
    async def handle_text(self, update: Update ,context: ContextTypes):
        state = UserState.get(context)
        
        if state == UserState.SETTINGS_ADD_API_KEY:
            await self.handle_api_key(update, context)
        
        elif state == UserState.SETTINGS_CREATE_ACCOUNT:
            await self.handle_api_key(update, context)

    async def handle_api_key(self, update: Update, context:ContextTypes.DEFAULT_TYPE):
        api_key = update.message.text

        print(f"WTF is this Api key : {api_key}")
        
        await update.message.reply_text("Okay We got your API key 🥳")
        UserState.clear(context)
    
    async def handle_create_account(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_data = update.message.text

        print(f"User data: {user_data}")

        await update.message.reply_text("Account data received ✅")
        UserState.clear(context)



# This is the main class for [settings, chat, text handlers]
class Bothandler:
    def __init__(self):
        self.poll = PollHandler()
        self.chat_handler = ChatHandler(self.poll)
        self.settings_handler = SettingsHandler()
        
        self.text_router = TextRouter(
            self.chat_handler,
            self.settings_handler,
        )

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Welcome to Hidden AI")
        

    async def whoami(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        data = f"""
            User ID : {user.id}
            Username : @{user.username}
            is_Bot : {user.is_bot}  
            created at : {user.first_name}
        """
        await update.message.reply_text(data)

    
    def register(self, app):
        app.add_handler(CommandHandler("start", self.start))   # Bothandler
        app.add_handler(CommandHandler("whoami", self.whoami))  # Bothandler
        app.add_handler(CommandHandler("settings", self.settings_handler.settings))  # SettingHandler
        
        # Agent Callings 
        app.add_handler(PollAnswerHandler(self.poll.create_quiz)) # Calls by agent

        app.add_handler(
            CallbackQueryHandler(
                self.settings_handler.handle_buttons,
                pattern="^settings:"
            )
        )
        
        app.add_handler(
            MessageHandler(
                filters.TEXT & ~filters.COMMAND, 
                callback=self.text_router.handle,
            )
        )

