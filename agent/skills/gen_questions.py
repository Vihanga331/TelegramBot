from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.tools import tool

from langchain_core.runnables import RunnableConfig

from app.schema import QuestionSchema


# "openrouter:tencent/hy3:free"
# "google_genai:gemini-3.5-flash"



class Questions:
    def __init__(self, poll):
        # agent
        self.generate = tool(self.gen_quiz, args_schema=QuestionSchema)
        self.poll = poll

    async def gen_quiz(self, questions : list[Questions], config: RunnableConfig = None) -> str:
        """Generate structured quiz questions based on a user topic description."""
        
        update = config["configurable"]["update"]

        for question in questions:
            print(f"{question}\n")


        # call the pollhandler here
        await self.poll.create_quiz(
            update=update,
            questions=questions
            )

        return "quiz_completed !"
