import os
from langchain import agents
from langchain.agents import create_agent

from langchain.chat_models import init_chat_model



API_KEY = os.getenv("OPENROUTER_API_KEY")

model = init_chat_model(
    model="openrouter:poolside/laguna-xs-2.1:free",
    temperature=0.7,
)

agent = create_agent(
    model=model,
    tools=[],
    system_prompt="You are a helpful assistant"
)



# full = None  # None | AIMessageChunk
# for chunk in model.stream("What color is the sky?"):
#     full = chunk if full is None else full + chunk
#     print(full.text)


# # The
# # The sky
# # The sky is
# # The sky is typically
# # The sky is typically blue
# # ...

# print(full.content_blocks)
# # [{"type": "text", "text": "The sky is typically blue..."}]