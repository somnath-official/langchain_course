from langchain.agents import create_agent

from models.ollama import ollama_llm
from tools import search

tools = [search]
llm = ollama_llm

agent = create_agent(model=llm, tools=tools)
