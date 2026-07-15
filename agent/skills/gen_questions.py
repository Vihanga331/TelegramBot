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
        self.q_agent = create_agent(
            model=model,   # Add gemini model for reasoning
            system_prompt=Q_MODEL_PROMPT,
            response_format=ToolStrategy(
                QuestionSchema
            )
        )

        self.generate = tool(self.gen_quiz)
        self.poll = poll

    async def gen_quiz(self, topic : str, question_count : int = 5, config: RunnableConfig = None) -> str:
        """Generate structured quiz questions based on a user topic description."""
        

        update = config["configurable"]["update"]

        print(f"message :{topic}")
        prompt = f"""Topic: {topic}, Number of questions: {question_count}"""

        questions = await self.q_agent.ainvoke(
                    {
                        "messages": [{"role": "user", "content": prompt}]
                    }
                )

        schema = questions['structured_response']  # add error handling
        questions = schema.question_id

        for question in questions:
            print(f"{question}\n")


        # call the pollhandler here
        await self.poll.create_quiz(
            update=update,
            question_schema=schema
            )

        return "quiz generated !"


# add AI review t this.
# frist of all learn the git . then branch the project and adjust multiagent to 
# single agent.



# Learn more about this tool calling
# Learn ResponceConfig

# side Quest - just learn some theory and apply them. 
#  - Asyncrounous Programming,
#  - Cloud Deployment
#  - Than langchain tool