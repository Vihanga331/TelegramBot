from dataclasses import dataclass
from langchain import agents
from langchain.chat_models import init_chat_model

from langchain.agents import create_agent
from agent.skills.youtube import Youtube
from agent.skills.gen_questions import Questions


from telegram import Update
from telegram.ext import ContextTypes


import time as t


PROMPT = """
You are a helpful Telegram assistant.

common restrictions:
-For normal responce use max characters: 4096.
-Never mention internal tools, agents, schemas, or implementation details.

- If you don't want to call any tool, answer normally in a few sentences.
"""


# "openrouter:poolside/laguna-xs-2.1:free"

class ToolHandler:
    def __init__(self):
        pass




class Agent:
    def __init__(self, poll):  
        self.youtube = Youtube()
        self.questions = Questions(poll)
        self.tool_handler = ToolHandler()
        self.model = init_chat_model(
            "google/gemma-4-26b-a4b-it:free",
            model_provider="openrouter",
        )

        self.agent = create_agent(
            model=self.model, # meta-llama/llama-3.2-3b-instruct:free , google_genai:gemini-3.5-flash
            tools=[self.youtube.search, self.questions.generate],
            system_prompt=PROMPT,
        )


    async def chat(self, message: str, update : Update, context : ContextTypes):
        try:
            print("agent called")
            start = t.perf_counter()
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

            # handle result in here with ToolHandler

            # just learn that confic and realtime tool calling
            # also add memory with a database

            raw_txt = result["messages"][-1].content_blocks
            print(raw_txt)
            
            end = t.perf_counter()
            print(start, end)

            return raw_txt[-1]['text']
        
        except Exception as e:
            return f"Error : {e}"



# Learn agentic loop (advance theory not the tool calling loop)
