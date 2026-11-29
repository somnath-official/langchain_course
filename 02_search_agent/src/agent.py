from langchain.agents import create_agent

from models.open_router import open_router_llm
from tools import search

tools = [search]
llm = open_router_llm

agent = create_agent(model=llm, tools=tools)
