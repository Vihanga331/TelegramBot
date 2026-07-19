from telegram import Update
class PollHandler:
    async def create_quiz(self, update: Update, questions : list):
        for q in questions:
            message = await update.message.reply_poll(
                question=q.question,
                options=q.options,
                type="quiz",
                correct_option_id=q.answer_id,
                is_anonymous=True,
                explanation=q.explanation,
            )

# parse_mode=ParseMode.MARKDOWN_V2