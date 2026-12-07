from langchain.chat_models import init_chat_model
from tools import available_tools

MODEL = "gemma4:latest"
PROVIDER="ollama"

llm = init_chat_model(model=f"{PROVIDER}:{MODEL}")
llm_with_tools = llm.bind_tools(tools=available_tools)