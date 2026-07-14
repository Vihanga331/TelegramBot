from telegram import Update
from telegram.ext import (
    ContextTypes
)

from app.schema import QuestionSchema, Question


class PollHandler:
    async def create_quiz(self, update: Update, question_schema : QuestionSchema):
        questions = question_schema.question_id
        for q in questions:
            message = await update.message.reply_poll(
                question=q.question,
                options=q.options,
                type="quiz",
                correct_option_id=q.answer_id,
                is_anonymous=True,
                explanation=q.explanation,
            )

        

        
        # context.bot_data[message.poll.id] = {
        #     "chat_id": update.effective_chat.id,
        #     "message_id": message.message_id,
        # }
        


    # async def receive_answer(
    #         self,
    #         update: Update,
    #         context: ContextTypes.DEFAULT_TYPE,
    #     ):
    #         """Called whenever a user votes."""

    #         answer = update.poll_answer

    #         print(f"User ID      : {answer.user.id}")
    #         print(f"Poll ID      : {answer.poll_id}")
    #         print(f"Selected     : {answer.option_ids}")


