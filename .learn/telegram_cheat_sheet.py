from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = "YOUR_BOT_TOKEN"
ADMIN_USER_ID = 123456789


# New one need to learn
def is_admin(update: Update) -> bool:
    user = update.effective_user
    return user is not None and user.id == ADMIN_USER_ID


# Reply to a message when command : /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Cheat Sheet Bot started.\n"
        "Try /help"
    )


# this is also a command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Commands:\n"
        "/start - start bot\n"
        "/whoami - get your user info\n"
        "/chat - get chat info\n"
        "/inspect - inspect message\n"
        "/echo <text> - repeat text\n"
        "/menu - show buttons\n"
        "/loading - edit message demo\n"
    )


async def whoami(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        f"User ID: {user.id}\n"
        f"First name: {user.first_name}\n"
        f"Last name: {user.last_name}\n"
        f"Username: @{user.username}\n"
        f"Is bot: {user.is_bot}"
    )


async def chat_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat

    await update.message.reply_text(
        f"Chat ID: {chat.id}\n"
        f"Chat type: {chat.type}\n"
        f"Title: {chat.title}"
    )


async def inspect(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    await msg.reply_text(
        f"Text: {msg.text}\n"
        f"Chat ID: {msg.chat_id}\n"
        f"Message ID: {msg.message_id}\n"
        f"Date: {msg.date}"
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)

    if not text:
        await update.message.reply_text("Usage: /echo hello world")
        return

    await update.message.reply_text(text)


async def loading(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("Loading...")
    await msg.edit_text("Done!")

# Check this for future builds 
async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("Status", callback_data="status"),
            InlineKeyboardButton("Logs", callback_data="logs"),
        ],
        [
            InlineKeyboardButton("Start Server", callback_data="start_server"),
            InlineKeyboardButton("Stop Server", callback_data="stop_server"),
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Control menu:",
        reply_markup=reply_markup
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    if not is_admin(update):
        await query.answer("Access denied.", show_alert=True)
        return

    await query.answer()

    action = query.data

    if action == "status":
        await query.edit_message_text("Server status: running placeholder")

    elif action == "logs":
        await query.edit_message_text("Logs: no logs yet")

    elif action == "start_server":
        await query.edit_message_text("Starting server placeholder")

    elif action == "stop_server":
        await query.edit_message_text("Stopping server placeholder")


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    await update.message.reply_text(
        f"Normal text received:\n{text}"
    )


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    doc = update.message.document

    await update.message.reply_text(
        f"Document received:\n"
        f"Name: {doc.file_name}\n"
        f"Type: {doc.mime_type}\n"
        f"Size: {doc.file_size}\n"
        f"File ID: {doc.file_id}"
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]

    await update.message.reply_text(
        f"Photo received!\n"
        f"File ID: {photo.file_id}"
    )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    print("Error:", context.error)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("whoami", whoami))
    app.add_handler(CommandHandler("chat", chat_info))
    app.add_handler(CommandHandler("inspect", inspect))
    app.add_handler(CommandHandler("echo", echo))
    app.add_handler(CommandHandler("loading", loading))
    app.add_handler(CommandHandler("menu", menu))

    # Buttons
    app.add_handler(CallbackQueryHandler(button_handler))

    # Files/media
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    # Normal text
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # Errors
    app.add_error_handler(error_handler)

    app.run_polling()


if __name__ == "__main__":
    main()