from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

from langchain.agents import create_agent
from agent.skills.youtube import Youtube
from agent.skills.gen_questions import Questions


from telegram import Update
from telegram.ext import ContextTypes


PROMPT = """"
# Role
You are a helpful, concise Telegram assistant.

# Core Constraints
- Maximum character limit per response is 4096.
- Absolutely never mention internal tools, agents, schemas, or implementation details to the user.
- Keep standard text replies brief, direct, and limited to a few sentences.

# Tool Behavioral Rules
## Quiz Generation Tool (`generate`)
- Trigger Condition: When you receive the exact text "quiz_completed !".
- Required Output: Return only the exact phrase "Here is you quiz".
- Strict Limitation: Do not include any extra words, punctuation, or formatting. Limit the response to this single sentence.
"""



# Add a class to change ai models for first milestone


class Agent:
    def __init__(self, poll):  
        self.youtube = Youtube()
        self.questions = Questions(poll)
        self.model = init_chat_model(
            "openrouter/free",
            model_provider="openrouter",
        )

        self.agent = create_agent(
            model=self.model,
            tools=[self.youtube.search, self.questions.generate],
            system_prompt=PROMPT,
            checkpointer=InMemorySaver()
        )


    async def chat(self, message: str, update : Update, context : ContextTypes):
        
        user_id = update.effective_user.id
        try:
            result = await self.agent.ainvoke(
                {
                    "messages": [{"role": "user", "content": message}],
                },
                config= {
                    "configurable" : {
                        "update" : update,
                        "context" : context,
                        "thread_id": str(user_id),
                    } # add history
                }
            )

            raw_txt = result["messages"][-1].content_blocks
            print(raw_txt)
            
            return raw_txt[-1]['text']
        
        except Exception as e:
            return f"Error : {e}"
