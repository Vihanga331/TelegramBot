from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.tools import tool

from langchain_core.runnables import RunnableConfig

from telegram.ext import (
    PollAnswerHandler,   
    CallbackQueryHandler,
    ContextTypes,
)

from app.schema import QuestionSchema, Question



Q_MODEL_PROMPT = """
You generate Telegram quiz questions.

Create exactly the requested number of questions about the given topic.

Rules:
- Each question must be clear and factually correct.
- Provide exactly 4 answer options.
- Only one option must be correct.
- `answer_id` must be the zero-based index of the correct option.
- Avoid duplicate questions.
- Keep each question short enough for a Telegram poll.
"""

# "openrouter:tencent/hy3:free"

model = init_chat_model(
    "gemini-3.5-flash", 
    model_provider="google_genai",
)


class Questions:
    def __init__(self, poll):
        # agent
        self.generate = tool(self.gen_quiz, args_schema=QuestionSchema)
        self.poll = poll

    async def gen_quiz(self, questions : list[Questions], config: RunnableConfig = None) -> str:
        """Generate structured quiz questions based on a user topic description."""
        
        print("Quiz tool called") # debug
        update = config["configurable"]["update"]

        for question in questions:
            print(f"{question}\n")


        # call the pollhandler here
        await self.poll.create_quiz(
            update=update,
            questions=questions
            )

        return "quiz generated !"




# Current problem :

# When handling two agents it consume more time and tokens.
# so i need to change it into one agent.

# to do it you need to learn how lanchain handle output.
# there is another problem , main agent don't give full user prompt to second-
# agent i only gives a short string. you need to give it a good prompt.









# add AI review t this.
# frist of all learn the git . then branch the project and adjust multiagent to 
# single agent.



# Learn more about this tool calling
# Learn ResponceConfig

# side Quest - just learn some theory and apply them. 
#  - Asyncrounous Programming,
#  - Cloud Deployment
#  - Than langchain tool