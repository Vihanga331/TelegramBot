from dataclasses import dataclass
from langchain import agents

from langchain.agents import create_agent
from agent.skills.youtube import Youtube
from agent.skills.gen_questions import Questions


from telegram import Update
from telegram.ext import ContextTypes

PROMPT = """
You are a helpful Telegram assistant.

Tool behavior:

- If you call `gen_questions` tool to generate quiz questions, do not write questions yourself.
wait for the tool to return  `quiz generated !`,
After it succeeds, reply exactly: "Here is your quiz"

- If no tool is needed, answer normally in a few sentences.

Never mention internal tools, agents, schemas, or implementation details.
"""


# "openrouter:poolside/laguna-xs-2.1:free"

class ToolHandler:
    def __init__(self):
        pass




class Agent:
    def __init__(self, poll):  # All handlers ther work with agent
        self.youtube = Youtube()
        self.questions = Questions(poll)
        self.tool_handler = ToolHandler()
        self.agent = create_agent(
            model="google_genai:gemini-3.5-flash", # Replace with high context window one
            tools=[self.youtube.search, self.questions.generate],
            system_prompt=PROMPT,
        )


    async def chat(self, message: str, update : Update, context : ContextTypes):
        try:
            print("agent called")
            result = await self.agent.ainvoke(
                {
                    "messages": [{"role": "user", "content": message}]
                },
                config= {
                    "configurable" : {
                        "update" : update,
                        "context" : context
                    }
                }
            )

            # just learn that confic and realtime tool calling
            # also add memory with a database

            raw_txt = result["messages"][-1].content_blocks
            print(raw_txt)
            
            return raw_txt[-1]['text']
        
        except Exception as e:
            return f"Error : {e}"

